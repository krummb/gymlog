"""More angles of the same pose: score how much of the main muscle each camera sees, fit the frame, render."""
from overview import *
import ten,na,nb2,nc,nd,ne,studio
from nb import *
from studio import *
TAB={}
for T in(ten.TEN if isinstance(ten.TEN,dict) else ALLT,na.NA,nb2.NB,nc.NC,nd.ND,ne.NE):TAB.update(T)
n0=208
def basis(y,p):y,p=math.radians(y),math.radians(p);f=v(math.sin(y)*math.cos(p),math.sin(p),math.cos(y)*math.cos(p));r=v(math.cos(y),0,-math.sin(y));return f,r,np.cross(f,r)
def scene(n,e):
    s=S();a,hi=TAB[n][0](s,e);X,J=pose(B,**a);s.p=[q for q in s.p if q[1]>1.5];return s,X,J,hi
def look(n,sc,cam):
    """share of the picture that is main muscle, and masks of body and equipment"""
    s,X,J,hi=sc;z=np.zeros(len(X));ed,es,m1,m2=field(D_,hi) if hi else (z,z,z-1,z-1)
    b=ras(X,normals(X,B.Q),B.Q,ed,m1,m2,'out/sc',cam,n0);bd=b[...,0]==1;q=0*bd>0;zq=np.full(bd.shape,9.)
    if s.p:Q=render(s,'P_sc',cam,n0);q=(Q[...,0]>1)&(Q[...,0]<9);zq=np.where(q,Q[...,4],9.)
    vis=bd&~(zq<b[...,4]);return int((vis&(b[...,8]>0)).sum()),bd,q
def fit(n,yaw,pit,scs=None,mar=1.07):
    c0=TAB[n][1];scs=scs or [scene(n,e) for e in((1,) if TAB[n][3] else(1,0))];f,r,u=basis(yaw,pit);h0=2.2;c=v(*c0[:3]);M=0
    for sc in scs:_,bd,q=look(n,sc,(*c,h0,yaw,pit));M=M|bd|q
    iy,ix=np.where(M);w=lambda i:((i+.5)/n0*2-1)*h0;x0,x1,y0,y1=w(ix.min()),w(ix.max()),-w(iy.max()),-w(iy.min());c=c+r*(x0+x1)/2+u*(y0+y1)/2;return (*np.round(c,3),round(max(x1-x0,y1-y0)/2*mar,3),yaw,pit)
def scan(n,yaws=range(-180,180,20),pits=(2,15,30)):
    sc=scene(n,1);c0=TAB[n][1];o=[]
    for p in pits:
        for y in yaws:o.append((look(n,sc,(*c0[:3],1.3,y,p))[0],y,p))
    base=look(n,sc,(*c0[:3],1.3,*c0[4:]))[0];o.sort(reverse=True);return base,o
if __name__=='__main__':
    for n in sys.argv[1:]:b,o=scan(n);print(n,'now',b,TAB[n][1][4:],'best',o[:9],flush=True)
