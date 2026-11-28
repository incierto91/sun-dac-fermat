# Claim L: for primes p not of the form 2^e+1 or 3*2^e+1:  f(p-1) <= (p+5)/4, hence g_c(p) <= (p+5)/4.
# Claim P2: c = +-3 (mod 8): g_c(2^e) = 2^(e-2) (e>=3);  c = +-1 (mod 8): g_c(2^e) <= 2^(e-3) for e >= 4 (fails at e=3, c=7 mod 8).
import gmpy2
def f_brute(d):
    seen=set()
    for k in range(1,2*d+3):
        t=(k*(k-1)//2)%d
        if t in seen: return k-1
        seen.add(t)
def g(c,m,cap=10**6):
    seen=set()
    for k in range(1,cap):
        v=pow(c,k*(k-1)//2,m)
        if v in seen: return k-1
        seen.add(v)
def fam(p):
    q=p-1
    while q%2==0: q//=2
    return q in (1,3)
v1=[p for p in range(3,30000) if gmpy2.is_prime(p) and not fam(p) and 4*f_brute(p-1)>p+5]
print("L (f(p-1), p<30000) violations:",v1)
v2=[(c,p) for c in range(2,13) for p in range(3,3000) if gmpy2.is_prime(p) and not fam(p) and c%p and 4*g(c,p)>p+5]
print("L (true g_c(p), c=2..12, p<3000) violations:",v2)
bad=[];edge=[]
for c in range(-31,32,2):
    if abs(c)<=1: continue
    for e in range(3,15):
        G=g(c,2**e); r=c%8
        if r in (3,5) and G!=2**(e-2): bad.append((c,e,G))
        if r in (1,7) and G>2**(e-3): (edge if e==3 else bad).append((c,e,G))
print("P2 failures (c odd, |c|<=31, 3<=e<=14):",bad," edge cases at e=3:",edge)
assert not v1 and not v2 and not bad
