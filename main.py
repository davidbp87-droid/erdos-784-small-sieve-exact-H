from fractions import Fraction
import sys
sys.setrecursionlimit(10000)
def H(n,C):
    covmask={a:sum(1<<m for m in range(a,n+1,a)) for a in range(2,n+1)}
    suffix=[0]*(n+3)
    for a in range(n,1,-1): suffix[a]=suffix[a+1]|covmask[a]
    best=[-1]; arg=[None]; nodes=[0]
    for trial in range(200):
        cost=Fraction(0); cov=0; chosen=[]; cand=list(range(2,n+1))
        while True:
            opts=[]
            for a in cand:
                if cost+Fraction(1,a)<=C:
                    gain=bin(covmask[a]&~cov).count('1')
                    if gain: opts.append((gain*a if trial==0 else gain*a/(1+((a*37+trial*13)%7)),a))
            if not opts: break
            opts.sort(reverse=True); a=opts[0][1]; chosen.append(a); cand.remove(a)
            cost+=Fraction(1,a); cov|=covmask[a]
        cur=bin(cov).count('1')
        if cur>best[0]: best[0],arg[0]=cur,tuple(sorted(chosen))
    def rec(a,cost,cov,chosen):
        nodes[0]+=1
        cur=bin(cov).count('1')
        if cur>best[0]: best[0],arg[0]=cur,tuple(chosen)
        if a>n: return
        if cur+bin(suffix[a]&~cov).count('1')<=best[0]: return
        if cost+Fraction(1,a)<=C:
            chosen.append(a); rec(a+1,cost+Fraction(1,a),cov|covmask[a],chosen); chosen.pop()
        rec(a+1,cost,cov,chosen)
    rec(2,Fraction(0),0,[])
    return n-best[0],arg[0],nodes[0]
if __name__=="__main__":
    nmax=int(sys.argv[1]) if len(sys.argv)>1 else 44
    print("C,n,H,example_A,nodes")
    for C in [int(sys.argv[2])] if len(sys.argv)>2 else [1,2]:
        for n in range(2,nmax+1):
            h,a,nodes=H(n,C)
            print(f"{C},{n},{h},\"{' '.join(map(str,a))}\",{nodes}",flush=True)
