"""Optional numerical search. Requires NumPy, SciPy and Clarabel.

This file is wholly outside the exact verification path. Pass requested case
indices as command-line arguments, or all cases are regenerated. No certificate
is written unless it passes a fresh exact arithmetic check.
"""
import os
for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","VECLIB_MAXIMUM_THREADS"):
    os.environ[key]="1"
import json, sys
from pathlib import Path
import numpy as np
import scipy.linalg
import scipy.sparse as sp
import clarabel as cb

from model import System, CASES
from check import verify


def dense(m):
    def row(r):
        a=np.zeros(m.d)
        for i,v in r.items():a[i]=float(v)
        return a
    E=np.array([row(x) for x in m.eq])
    A=np.array([row(x) for x in m.le])
    mats=[]
    for L,tag in m.psd:
        mats.append(np.array([[row(r) for r in x] for x in L]))
    return E,A,mats


def split(cells,k):
    """Symmetries of ordered pair kernels."""
    n=len(cells);R=[np.eye(n)]
    actions=[[cells.index((-i,-j,e)) for i,j,e in cells]]
    if k in (0,3):
        actions.append([cells.index((j,i,e)) for i,j,e in cells])
    for g in actions:
        Q=[]
        for V in R:
            w,U=np.linalg.eigh(V[:,g]@V.T)
            for M in (U.T[w<0],U.T[w>0]):
                if len(M):Q.append(M@V)
        R=Q
    return R


def optimize(m,A,B,T,objective=1.e5,tol=1.e-10):
    eps=1.e-9
    L=A@T
    norm=np.max(abs(L),axis=1)
    use=norm>eps
    G=L[use]/norm[use,None]
    C=[np.column_stack([G,-np.ones(len(G))])]
    K=[cb.NonnegativeConeT(len(G))]
    refs=[]
    for j,(X,(_,tag)) in enumerate(zip(B,m.psd)):
        Z=X@T
        for P in (split(m.cells,tag[1]) if tag[0]=='pair' else [np.eye(len(X))]):
            Y=np.einsum('ai,bj,ijq->abq',P,P,Z,optimize=True)
            u,d,v=np.linalg.svd(Y.reshape(len(Y),-1),full_matrices=False)
            Q=u[:,d>eps].T/np.sqrt(d[d>eps,None])
            if len(Q)==0:continue
            R=Q@P
            W=np.einsum('ai,bj,ijq->abq',R,R,Z,optimize=True)
            W=np.concatenate([W,np.eye(len(W))[:,:,None]],axis=2)
            i,l=np.tril_indices(len(W))
            C.append(-W[i,l]*np.where(i==l,1.,np.sqrt(2))[:,None])
            K.append(cb.PSDTriangleConeT(len(W)))
            refs.append((j,R))
    C=np.vstack(C)
    f=np.zeros(T.shape[1]);f[-1]=objective
    opt=cb.DefaultSettings();opt.max_threads=1;opt.max_iter=120
    opt.verbose=False
    opt.tol_gap_abs=opt.tol_gap_rel=opt.tol_feas=tol
    opt.chordal_decomposition_enable=False
    sol=cb.DefaultSolver(sp.csc_matrix((len(f),len(f))),f,sp.csc_matrix(C[:,1:]),-C[:,0],K,opt).solve()
    print('slack',sol.status,sol.obj_val_dual,'iteration',sol.iterations,flush=True)
    z=np.array(sol.z)
    pos=len(G)
    a=np.zeros(len(A));a[use]=z[:pos].clip(0)/norm[use]
    H=[np.empty((0,len(M))) for M in B]
    for j,R in refs:
        W=np.zeros((len(R),len(R)))
        i,l=np.tril_indices(len(R))
        W[i,l]=z[pos:pos+len(i)]/np.where(i==l,2,np.sqrt(2))
        pos+=len(i)
        d,U=np.linalg.eigh(W+W.T)
        F=np.diag(np.sqrt(np.maximum(0,d)))@U.T@R
        H[j]=np.vstack([H[j],F])
    assert pos==len(z)
    return a,H


def repair(A,B,T,a,H):
    """Least-squares Newton correction on the square factors."""
    L=A@T
    C=[X@T for X in B]
    b=np.sqrt(np.maximum(0,a))
    def evaluate(b,H):
        return ((b*b)@L - sum(np.einsum('ij,ijq->q',F.T@F,X) for F,X in zip(H,C)))
    d=evaluate(b,H)
    target=d.copy();target[1:]=0;target[0]*=.90
    assert target[0]>1.e-10
    for step in range(15):
        err=np.max(abs(d-target))
        print('  refinement',step,'target',target[0],'error',err,flush=True)
        if err<target[0]*1.e-5:break
        J=np.vstack([b[:,None]*L]+[(-np.einsum('ri,ijq->rjq',F,X)).reshape(-1,T.shape[1])
                                    for F,X in zip(H,C)])
        W=J.T@J
        if np.linalg.cond(W)>1.e14:
            delta=np.linalg.lstsq(J.T,(target-d)*.5,rcond=1.e-10)[0]
        else:
            delta=J@np.linalg.solve(W,(target-d)*.5)
        alpha=1
        while alpha>1.e-4:
            c=b+alpha*delta[:len(b)]
            i=len(b);K=[]
            for F in H:
                K.append(F+alpha*delta[i:i+F.size].reshape(F.shape))
                i+=F.size
            z=evaluate(c,K)
            if np.max(abs(z-target))<err:break
            alpha*=.5
        if alpha<=1.e-4:break
        b,H,d=c,K,z
    return b*b,H


@np.errstate(all="ignore")
def search(case,**kwargs):
    m=System(*case)
    E,A,B=dense(m)
    scale=np.abs(E).max(axis=1).clip(1.e-14)
    U,s,V=np.linalg.svd(E/scale[:,None],full_matrices=True)
    n=np.sum(s>1.e-9)
    R=V[n:].T
    Z=scipy.linalg.null_space(R[:1])
    T=R@np.column_stack((R[0]/np.sum(R[0]**2),Z))
    a,H=optimize(m,A,B,T,**kwargs)
    a,H=repair(A,B,T,a,H)
    f=a@A-sum(np.einsum("ij,ijq->q",F.T@F,X) for F,X in zip(H,B))
    target=T[:,0]@f
    g=-f;g[0]+=target
    y=U[:,:n]@((V[:n,:]@g)/s[:n])/scale
    d=f+y@E
    print('residual',d[0],np.max(abs(d[1:])),flush=True)
    mult=1.e12/np.sqrt(target)
    def rnd(M,f):return [round(float(x)*f) for x in M]
    cert=[rnd(y,mult**2),rnd(a,mult**2),[[rnd(r,mult) for r in F] for F in H]]
    verify(m,cert)
    return cert


def main(i):
    print('Case',i,CASES[i],flush=True)
    cert=search(CASES[i])
    Path(__file__).with_name('certificate%d.json'%i).write_text(json.dumps(cert,separators=(',',':'))+'\n')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run with assertions enabled.')
    for i in list(map(int,sys.argv[1:])) or range(len(CASES)):main(i)
