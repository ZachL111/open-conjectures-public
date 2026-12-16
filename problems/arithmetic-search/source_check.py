"""Check the recurrence transcription against the current OEIS data mirror."""
from cert import CLAIMS
from subprocess import check_output
import re

for w, (start, coeff) in CLAIMS.items():
    seq = 'A' + str(183301 + w)
    url = f'https://raw.githubusercontent.com/oeis/oeisdata/main/seq/A183/{seq}.seq'
    lines = check_output(['curl', '-fsSL', url], text=True).splitlines()
    line = next(s for s in lines if s.startswith('%F') and 'a(n)=' in s.replace(' ',''))
    rhs = line.replace(' ','').split('a(n)=', 1)[1].rstrip('.')
    terms, sep, cut = rhs.partition('forn>')
    expected = int(cut)+1 if sep else len(coeff)+1
    values = [0]*len(coeff)
    pattern = r'([+-]?)(?:(\d+)\*)?a\(n-(\d+)\)'
    if re.sub(pattern, '', terms):
        raise ValueError(line)
    for sign, mult, lag in re.findall(pattern, terms):
        values[int(lag)-1] += (-1 if sign == '-' else 1)*int(mult or '1')
    if tuple(values) != coeff or expected != start:
        raise ArithmeticError(seq)
    print(seq, 'matches', len(coeff), 'lags from', start)
