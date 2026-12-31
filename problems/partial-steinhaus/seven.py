"""Direct verification of a 7-partial Steinhaus set using exact integers."""
from itertools import combinations

# Seeds lifted as split ternary forms a s^2 + b s t + c t^2.
SEEDS = [(1,0,7),(22,0,36),(15,0,45),(8,0,25),(43,0,33),
         (43,15,21),(36,29,43),(22,1,17),(8,2,44)]

def rotate(x):
    a,b,c=x
    return ((29*29*a+29*34*b+34*34*c)%49,
            (2*29*4*a+(29*29+4*34)*b+2*34*29*c)%49,
            (4*4*a+4*29*b+29*29*c)%49)

def lift7():
    pts={(0,0,0)}
    for seed in SEEDS:
        x=seed
        for _ in range(8):
            for sign in (1,-1):
                for k in range(1,7):
                    a,b,c=x
                    b*=sign
                    # u=2, v=17 satisfy u^2+v^2=-1 modulo 49.
                    pts.add(tuple((k**7*t)%49 for t in
                                  (a+c,2*(a-c)-17*b,17*(a-c)+2*b)))
            x=rotate(x)
    return sorted(pts)

def main():
    pts=lift7()
    assert len(pts)==343
    assert len(set(tuple(t%7 for t in p) for p in pts))==343
    count=0
    for p,q in combinations(pts,2):
        assert sum((a-b)**2 for a,b in zip(p,q))%49
        count+=1
    print(f"343 residues covered, {count} distinct pairs, 0 integer squared lengths.")
if __name__=="__main__":
    main()
