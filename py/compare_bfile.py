# Compare D(2,n), n<=10000, from build/dips (query mode) with the OEIS A392732 b-file (data/b392732.txt).
import subprocess, re, os
if not os.path.exists('data/b392732.txt'): print("data/b392732.txt not available: skipped"); raise SystemExit
b={int(l.split()[0]):int(l.split()[1]) for l in open('data/b392732.txt') if l.strip() and not l.startswith('#')}
N=10000
out=subprocess.run(['build/dips','2',str(N),'0','4.3']+[str(n) for n in range(1,N+1)],capture_output=True,text=True).stdout
Q={int(n):int(d) for n,d in re.findall(r"^Q c=-?\d+ n=(\d+) D=(-?\d+)",out,re.M)}
bad=[n for n in range(1,N+1) if Q[n]!=b[n]]
print(f"A392732 b-file vs dips, n<={N}: mismatches",len(bad),bad[:5]); assert not bad
