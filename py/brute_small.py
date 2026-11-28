# Literal definition: D(c,n) = min m >= 1 such that c^(k(k-1)/2), k=1..n, are pairwise distinct mod m.
# Pure Python integers (pow(c, e, m)), no orders, no recurrence. Compared with build/dips for n <= N.
import subprocess, re
def D(c,n):
    m=1
    while True:
        if len({pow(c,k*(k-1)//2,m) for k in range(1,n+1)})==n: return m
        m+=1
N=150; bad=0
cs=[x for x in range(-12,13) if abs(x)>1]+[37,-37,117]
for c in cs:
    py=[D(c,n) for n in range(1,N+1)]
    out=subprocess.run(['build/dips',str(c),str(N),'0','4.5']+[str(n) for n in range(1,N+1)],
                       capture_output=True,text=True,env={'OMP_NUM_THREADS':'1'}).stdout
    Q={int(n):int(d) for n,d in re.findall(r"^Q c=-?\d+ n=(\d+) D=(-?\d+)",out,re.M)}
    diff=[n for n in range(1,N+1) if Q[n]!=py[n-1]]
    bad+=len(diff); print(f"c={c}: mismatches {diff[:5]}")
print("TOTAL mismatches:",bad); assert bad==0
