"""Check the rational 5-partial Steinhaus example using only exact integers."""
from itertools import product, combinations
from collections import Counter

def lift(x):
    a,b,c=x
    A=a**5+5*(c+a*b**4+3*a*a*b*b*c)
    B=b**5+5*(-b*c**4-b*a**4+3*a*b**3*c+3*a*a*b*c*c)
    C=c**5+5*(-a+c*b**4+3*a*c*c*b*b)
    return ((A-C)%25, B%25, 7*(A+C)%25)

def main():
    pts=[lift(x) for x in product(range(5),repeat=3)]
    assert len(set(tuple(t%5 for t in p) for p in pts))==125
    counts=Counter(sum((x-y)**2 for x,y in zip(p,q))%25
                   for p,q in combinations(pts,2))
    assert sum(counts.values())==7750 and counts[0]==0
    print("125 residues covered, 7750 distinct pairs, 0 integer squared lengths.")
    print("Histogram by squared numerator modulo 25")
    print([counts[t] for t in range(25)])
if __name__=="__main__":
    main()
