"""New figure (real body mesh) in the picture style: pose(), muscles, props, outline, arrow."""
import sys;sys.path.insert(0,'/home/claude/w')
import colours as K
from batch5 import *
import skin,os
from look import BODY,posed
from skin import masks,pose,normals,ras,rot
import pickle
F='out/BODY.pkl'
if os.path.exists(F) and os.path.getmtime(F)>max(os.path.getmtime(f) for f in('skin.py','mesh.py','look.py')):B,M=pickle.load(open(F,'rb'))
else:
    B=BODY();M=masks(B);pickle.dump((B,M),open(F,'wb'))
LA=np.linalg.norm(B.J['l-elbow']-B.J['l-shoulder']),np.linalg.norm(B.J['l-hand']-B.J['l-elbow'])
FJ=[f'finger-{k}-{m}' for k in(2,3,4,5) for m in(1,2,3,4)]
def ang(a,b,c):a,b,c=map(np.asarray,(a,b,c));return math.degrees(math.acos(np.clip(nz(a-b)@nz(c-b),-1,1)))
def meas(P):return {k+s:round(ang(P[a+s],P[b+s],P[c+s])) for k,a,b,c in(('elbow','s','e','w'),('knee','h','k','a')) for s in'LR'}
def straight(deg):return math.sqrt(LA[0]**2+LA[1]**2-2*LA[0]*LA[1]*math.cos(math.radians(deg)))
GO=[.088,.028]     # centre of a closed fist from the wrist: along the hand, out from the palm
def grip(c,hd,pn):hd=nz(v(*hd));pn=nz(v(*pn)-hd*(hd@v(*pn)));return tuple(v(*c)-hd*GO[0]-pn*GO[1])
def floor(X,cam,n):
    k=np.exp(-np.clip(X[:,1],0,9)/.05);Y=X.copy();Y[:,1]=.002*k;b=ras(Y,np.tile([0,1.,0],(len(X),1)),B.Q,k,k*0,k*0,'out/fl',cam,n);return blur(b[...,7]*(b[...,0]==1),14)*.9
def draw(n,f,cam,ar,hold=False,N=1040):
    P[n]=(None,cam);AR[n]=ar;res={}
    if hold:HOLD.add(n)
    for e in((1,) if hold else(1,0)):
        s=S();a,hi=f(s,e);X,J=pose(B,**a);b=posed(B,M,X,cam,hi,N);bd=b[...,0]==1
        s.p=[q for q in s.p if q[1]>1.5];qf=f'out/P_{n}_{e}q.buf'
        if s.p:
            q=render(s,f'P_{n}_{e}q',cam,N);qa=np.where(q[...,0]==9,(1-q[...,5])*.6+(1-q[...,6])*.25,0)
        elif os.path.exists(qf):os.remove(qf);qa=0
        else:qa=0
        sh=np.clip(floor(X,cam,N)+qa,0,1);fl=~bd&(sh>.004);b[...,0]=np.where(fl,9,b[...,0]);b[...,5]=np.where(fl,1-sh/.85,1);b[...,6]=np.where(fl,1-sh/.85,1)
        b.astype('<f4').tofile(f'out/P_{n}_{e}b.buf');res[e]=(X,J);print(n,'end' if e else 'start',meas(J),flush=True)
    return res
