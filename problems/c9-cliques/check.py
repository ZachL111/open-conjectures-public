"""A direct check of the alphabet examples, independent of the search."""
from itertools import product, permutations
from pathlib import Path

if not __debug__:
    raise SystemExit("Remove -O to enable assertions.")


Z=range(9)
W=set(product(Z,repeat=3))
P={(x,y,z) for x,y,z in W if (x+2*y+4*z)%9==0}
planes={(u,v,c):{(x,y,(u*x+v*y+c)%9) for x,y in product(Z,repeat=2)}
        for u,v,c in product((2,-2,4,-4),(2,-2,4,-4),Z) if abs(u)!=abs(v)}
assert len(planes)==72 and P==planes[2,4,0]


def add(x,y):
    return tuple((u+v)%9 for u,v in zip(x,y))


def cover(origins):
    assert len(origins)==81
    return {add(x,v) for x in origins for v in product(range(2),repeat=3)}


def sole(alphabet):
    assert len(alphabet)==643
    result=[key for key,plane in planes.items() if plane<=alphabet]
    assert len(result)==1
    return result[0]


def normalized(holes,uvc):
    # Map the unique surviving plane z=ux+vy+c to P.
    u,v,c=uvc
    base={(x,y,(z-c)%9) for x,y,z in holes}
    for perm in permutations(range(3)):
        for signs in product((-1,1),repeat=3):
            def transform(x):
                return tuple((s*x[j])%9 for s,j in zip(signs,perm))
            if {transform(p) for p in planes[u,v,0]}!=P:
                continue
            fixed={transform(x) for x in base}
            for p in P:
                yield frozenset(add(p,x) for x in fixed)


origins=P-{(0,0,0),(0,2,8)}|{(0,1,8),(0,3,8)}
U=cover(origins)
assert len(U)==644 and (7,1,3) in U
assert {k for k,p in planes.items() if p<=U}=={(2,4,3),(2,4,5),(-4,-2,6)}
assert sole(U-{(7,1,3)})==(2,4,5)
print('643-point example has unique plane z=2x+4y+5')
seen=set()
for line in Path(__file__).with_name("verify.txt").read_text().splitlines():
    row=line.split()
    if row[0]!='orbit':
        continue
    assert row[3:5]==['34992','holes'] and row[91]=='origins'
    holes={tuple(map(int,p)) for p in row[5:91]}
    origins={tuple(map(int,p)) for p in row[92:]}
    assert origins<=W and W-holes<=cover(origins)
    uvc=sole(W-holes)
    forms=set(normalized(holes,uvc))
    assert len(forms)==486 and forms.isdisjoint(seen)
    seen.update(forms)
assert len(seen)==486*27
assert any(b in seen for b in normalized(W-(U-{(7,1,3)}),(2,4,5)))
print('27 distinct free orbits, each with a verified 81-cube cover and exactly one plane')
