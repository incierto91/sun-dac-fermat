# Asserts every number of the table in the MO answer, from BOTH implementations' logs.
import re
def load(path,pat):
    d={}
    for l in open(path):
        m=re.match(pat,l)
        if m: d[(int(m[1]),int(m[2]))]=int(m[3])
    return d
A=load('logs/log_dips.txt',r"Q c=(-?\d+) n=(\d+) D=(-?\d+)")
B=load('logs/log_verify_pow.txt',r"c=(-?\d+) n=(\d+) D=(-?\d+)")
table={ 33:(97,[5,-5,7,10]), 65:(193,[5,-5,10]), 2**16:(65537,[3,5,-5,7,10]), 2**18:(786433,[5,-5,10]) }
for n,(D,cs) in table.items():
    for c in cs:
        assert A[(c,n)]==D==B[(c,n)], (c,n,A.get((c,n)),B.get((c,n)))
    print(f"n={n}: s_a(n)={D} for a in {cs}; ratio {D/n:.5f}  [dips == verify_pow == table]")
for (c,n,D) in [(5,33,97),(5,65,193),(7,33,97),(3,16,17),(5,256,257)]:   # Lean certificates
    assert A[(c,n)]==D==B[(c,n)]
# the two implementations agree on every common query
common=[k for k in A if k in B]
assert all(A[k]==B[k] for k in common); print("dips and verify_pow agree on",len(common),"common values")
print("TABLE OK")
