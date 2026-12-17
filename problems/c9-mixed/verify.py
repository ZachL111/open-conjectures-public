"""Run the exact searches and check explicit feasible codes independently."""
from itertools import combinations, product
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

def check(t, rows, expected):
    cells = [(i,j,int(c)) for i,row in enumerate(rows.split())
             for j,c in enumerate(row) if c != '.']
    assert len(cells) == expected
    for i,j,a in cells:
        assert 0 <= a < t and i < 9 and j < 9
    for (i,j,a),(k,l,b) in combinations(cells,2):
        if (i-k)%9 in (8,0,1) and (j-l)%9 in (8,0,1):
            assert (a-b)%t in (1,t-1)
    print("labels", t, "size", expected)

check(5,"""
0.01.1.3.
.1..2.2.4
0.23.3.3.
.1..4.4.4
0.23.0.0.
.1..4.1.1
2.23.0.2.
.3..4.1.3
.4..0.2.4
""",40)
check(7,"""
0.0654.2.
.1....3.1
.2.06.4.2
3.1..5.3.
4.2..6.4.
.3.10.5.5
.4....6.6
5.3210.0.
6......1.
""",38)
for C in [[(0,), (2,), (4,), (6,)],
          [(x,(2*x+b)%9) for x,b in product(range(9), (0,4))],
          [(x,y,(2*x+4*y)%9) for x,y in product(range(9),repeat=2)]]:
    assert all(any((x-y)%9 not in (8,0,1) for x,y in zip(p,q))
               for p,q in combinations(C,2))
    print("dimension",len(C[0]),"independent",len(C))
assert 4**3 < 81 and 18**3 < 81**2
assert 1516**3 < 81**5 < 1517**3
with TemporaryDirectory() as tmp:
    exe = Path(tmp)/'test'
    run(['g++','-O3','-std=c++17',str(Path(__file__).with_suffix('.cpp')),
         '-o',str(exe)],check=True)
    for t,total in [(7,10902),(9,510070)]:
        result = run([str(exe),str(t)],text=True,capture_output=True,check=True)
        assert result.stdout.endswith(f"tested {total}\n")
        print(result.stdout,end='')
