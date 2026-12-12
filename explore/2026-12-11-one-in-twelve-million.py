import numpy as np, math
f={'partly yellow car':1/10,'man with mustache':1/4,'girl with ponytail':1/10,'girl with blond hair':1/3,'Black man with beard':1/10,'interracial couple in car':1/1000}
p=math.prod(f.values()); print("p = 1/%d"%round(1/p))
rng=np.random.default_rng(1968)
for N in [1_000_000,3_000_000,12_000_000,30_000_000]:
    lam=N*p
    court=(1-math.exp(-lam)-lam*math.exp(-lam))/(1-math.exp(-lam))
    guilt=(1-math.exp(-lam))/lam   # P(the guilty couple is the one you caught | it matches), other matches ~Poisson
    # simulate: guilty couple matches for sure; others ~ Binomial(N-1,p); police pick one matcher at random
    M=rng.binomial(N-1,p,size=2_000_000)
    sim=np.mean(1/(1+M))
    print(f"N={N:>10,}  lam={lam:5.2f}  court P(>1|>=1)={court:.3f}  P(caught=guilty)={guilt:.3f} sim={sim:.3f}")
