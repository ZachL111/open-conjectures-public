"""Optional online comparison with R. H. Hardin's OEIS tables."""
import json
from pathlib import Path
from subprocess import check_output

data = json.loads(Path(__file__).with_name('fractions.json').read_text())
for width, pair in data.items():
    num = 183301 + int(width)
    url = f'https://oeis.org/A{num}/b{num}.txt'
    lines = check_output(['curl','-fsSL',url], text=True).splitlines()
    table = dict(tuple(map(int, line.split())) for line in lines
                 if line.strip() and not line.startswith('#'))
    p,q = pair['P'],pair['Q']
    a = [0]
    for i in range(1,201):
        a.append((p[i] if i<len(p) else 0)-sum(q[j]*a[i-j] for j in range(1,min(i+1,len(q)))))
        if a[i]!=table[i]:
            raise ArithmeticError((width,i))
    print(url, '200/200')
