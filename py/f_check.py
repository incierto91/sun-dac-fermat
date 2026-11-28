# Claim F: f(d) = max n with T_1..T_n distinct mod d (T_k = k(k-1)/2).
# Formula: d = 2^a * m (m odd)  =>  f(d) = (min_{s*t=m} (2^(a+1)*s + t) - 1) / 2.   Checked vs brute force.
from sympy import divisors
def f_brute(d):
    seen=set()
    for k in range(1,2*d+3):
        t=(k*(k-1)//2)%d
        if t in seen: return k-1
        seen.add(t)
def f_formula(d):
    a=0;m=d
    while m%2==0: m//=2;a+=1
    return (min((2**(a+1))*s+m//s for s in divisors(m))-1)//2
LIM=20000
bad=[d for d in range(1,LIM+1) if f_brute(d)!=f_formula(d)]
print(f"F: mismatches for d<={LIM}:",len(bad),bad[:10])
assert not bad
