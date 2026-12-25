"""Shared helpers for the full set with the new figure."""
from ten import *
from batch4 import stack,cab
Z3=(0,0,1);D=(0,-1,0);U=(0,1,0);NOA=lambda c,n:''
LR=(('L',-1),('R',1));RL=(('L',1),('R',-1))     # side view facing +x / front view facing +z
def V(*a):return np.array(a,float)
def reg(*p):return W_[:,[i for i,b in enumerate(B.bn) if b.startswith(p)]].sum(1)>.7
TRK=reg('spine','pelvis','root','breast');HEAD=reg('head');FEET=reg('foot','toe')
def legd(k):return math.sqrt(TH**2+SH_**2-2*TH*SH_*math.cos(math.radians(k)))     # hip to ankle at a knee angle
def aim(a,k,d,deg):
    """arm with a given elbow angle, wrist in direction d from the real shoulder joint"""
    d=nz(V(*d));r=list(a['arms'][k])
    for _ in range(4):
        J=Jp(a);r[0]=tuple(J['s'+k]+d*straight(deg));a['arms'][k]=tuple(r)
    return a
def togrip(a,k,mkc,x0,deg,step=.01):
    """solve one free coordinate of the grip point so the elbow gets its angle; returns pose and grip point"""
    r=a['arms'][k];hd,pn=r[2],r[3]
    def f(x):
        a['arms'][k]=(grip(mkc(x[0]),hd,pn),)+tuple(r[1:]);J=Jp(a);return [(ang(J['s'+k],J['e'+k],J['w'+k])-deg)/8+30*np.linalg.norm(J['g'+k]-V(*mkc(x[0])))]
    x=least_squares(f,[x0],diff_step=step).x[0];f([x]);return V(*mkc(x))
def flat(w,d,pn=D,cu=-.17):return lambda pole:(tuple(w),pole,tuple(d),pn,cu)
def run(T,ns,sheetfn='l2.png',c=4,z=640,chk={}):
    for n in ns:
        f,cam,ar,h=T[n][:4];r=draw(n,f,cam,ar,bool(h));rgba(n).save(f'out/N_{n}.png');X,J=r[1]
        print('   lowest cm',round(X[:,1].min()*100,1),'trunk deg',round(math.degrees(math.asin(np.clip(J_up(J),-1,1)))),end=' ')
        if n in chk:print(chk[n](X,J,r),end='')
        print(flush=True)
    sheet2(ns,sheetfn,c,z)
