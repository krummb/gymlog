from batch5 import *
from overview import sheet
ALL=list(P)
if __name__=='__main__':
    ns=[a for a in sys.argv[1:] if a!='-p'] or ALL
    if '-p' in sys.argv:NR[0]=520
    for n in ns:rend(n);rgba(n,'alpha').save(f'out/C1_{n}.png');print(n,flush=True)
    for i in range(0,len(ALL),18):sheet(ALL[i:i+18],f'a{i//18}.png',6,330)
