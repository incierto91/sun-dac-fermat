# (a) all a <= 4000 with 3*2^a+1 prime (BPSW via gmpy2), compared with OEIS A002253 (if data/b002253.txt exists)
# (b) Proth certificate with base 5: 5^((p-1)/2) = -1 (mod p)  =>  p prime (Proth, 3 < 2^a) and (5/p) = -1 (Euler)
# (c) (5/p) = -1  <=>  a = 1,2 (mod 4)   (quadratic reciprocity: (5/p) = (p/5), p = 3*2^a+1)
import gmpy2, os
found=[a for a in range(1,4001) if gmpy2.is_prime(3*gmpy2.mpz(2)**a+1)]
print("a<=4000 with 3*2^a+1 prime (BPSW):",found)
if os.path.exists('data/b002253.txt'):
    A=[int(l.split()[1]) for l in open('data/b002253.txt') if l.strip() and not l.startswith('#')]
    ok=found==[a for a in A if a<=4000]; print("matches OEIS A002253 for a<=4000:",ok); assert ok
else: print("(data/b002253.txt not available: OEIS comparison skipped)")
cert=[];res=[]
for a in found:
    p=3*gmpy2.mpz(2)**a+1; e=gmpy2.powmod(5,(p-1)//2,p)
    if e==p-1: cert.append(a)
    elif e==1: res.append(a)
    else: raise SystemExit(f"unexpected {a}")
print("Proth certificate, base 5 ((5/p)=-1):",cert,len(cert))
print("(5/p)=+1:",res)
assert cert==[a for a in found if a%4 in (1,2)] and res==[a for a in found if a%4 in (0,3)]
print("(5/p)=-1 iff a = 1,2 (mod 4): verified on all",len(found),"primes")
