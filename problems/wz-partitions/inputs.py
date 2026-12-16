from low import parts,cutoff
for i,lam in enumerate(parts,1):
    for kind in 'BCD':print(i,kind,cutoff(lam,kind),len(lam),*lam)
