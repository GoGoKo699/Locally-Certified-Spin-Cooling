"""Finite moment program for a bath with arbitrary exchangeable correlations."""
import numpy as np
from scipy.optimize import linprog
from scipy.stats import binom
from math import comb
for n in (20,40,80):
    p=.2
    for r in (1,2):
        j=np.arange(n+1)
        z=(j-n*p)/np.sqrt(n*p*(1-p))
        M=np.array([z**i for i in range(2*r+1)])
        b=M@binom.pmf(j,n,p)
        slots=2**(n-n//10)
        fraction=[]
        for k in range(n+1):
            size=comb(n,k)
            take=min(slots,size)
            fraction.append(take/size)
            slots-=take
        err=1-np.array(fraction)
        sol=linprog(-err,A_eq=M,b_eq=b,method='highs')
        assert sol.success and max(abs(M@sol.x-b))<1e-6
        iid=err@binom.pmf(j,n,p)
        assert -sol.fun>iid*1.1
        # Uniform layer adversary forces failure on a shell bigger than the output subspace.
        floor=np.array([max(0,1-2**(n-n//10)/comb(n,k)) for k in range(n+1)])
        assert floor@sol.x<=-sol.fun+1e-8
        print(n,r,round(-sol.fun,7),round(iid,7))
print('Moment matching and failure bounds passed.')
