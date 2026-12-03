import itertools, random
def efx(alloc, V, n):
    B=[[g for g,a in enumerate(alloc) if a==i] for i in range(n)]
    for i in range(n):
        mine=sum(V[i][g] for g in B[i])
        for j in range(n):
            if i==j or not B[j]: continue
            theirs=sum(V[i][g] for g in B[j])
            if mine < theirs - min(V[i][g] for g in B[j]): return False
    return True
def ef(alloc,V,n):
    B=[[g for g,a in enumerate(alloc) if a==i] for i in range(n)]
    for i in range(n):
        mine=sum(V[i][g] for g in B[i])
        for j in range(n):
            if mine < sum(V[i][g] for g in B[j]): return False
    return True
random.seed(2)
for n,m in [(2,6),(3,6),(3,8),(4,8)]:
    fr=[];frEF=[];none=0;noEF=0
    for t in range(60):
        V=[[random.random() for _ in range(m)] for _ in range(n)]
        tot=0;c=0;e=0
        for a in itertools.product(range(n),repeat=m):
            tot+=1
            if efx(a,V,n): c+=1
            if ef(a,V,n): e+=1
        fr.append(c/tot); frEF.append(e/tot); none+= c==0; noEF+= e==0
    print(n,m,"EFX frac %.4f"%(sum(fr)/len(fr)),"instances w/o EFX",none,"| EF frac %.4f"%(sum(frEF)/len(frEF)),"w/o EF",noEF)
