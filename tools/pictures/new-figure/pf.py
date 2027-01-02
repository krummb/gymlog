"""2 Jan: scapular pull-up, pull-up with the shoulder blades first, close-up of the hands in the face pull."""
from nw import *
BY=t5.BY
def rack(s):
    s.cone(v(-.70,BY,0),v(.70,BY,0),.0145,.0145,mat=3)
    for q in(-1,1):s.box(v(q*.72,1.19,0),v(.03,1.19,.03));s.box(v(q*.72,.02,0),v(.04,.02,.25))
S_UP,S_DN=1.30,.70
@cache
def hangp(e):
    """straight arms; e 0 = shoulders by the ears, 1 = shoulder blades pulled down (body 4 cm up)"""
    a0=dict(t5.pupp(0));t=straight(172)
    a=dict(a0,shrug=S_UP+(S_DN-S_UP)*e,up=nz(v(0,1,-.02+.05*e)),look=(0,1,.03*e));a['legs']=dict(a0['legs']);a['arms']=dict(a0['arms'])
    for _ in range(8):
        J=Jp(a);d=J['sR']-v(*a['arms']['R'][0]);dy=-math.sqrt(t*t-d[0]**2-d[2]**2)-d[1];a['hip']=v(*a['hip'])+v(0,dy,0);a['legs']={k:(tuple(v(*x[0])+v(0,dy,0)),)+tuple(x[1:]) for k,x in a['legs'].items()}
    return a
HI={('lat',''):1,('ltrap',''):1}
def scap(s,e):rack(s);return hangp(e),HI
def pullp(t):
    """t 0..1 shoulder blades down with straight arms, 1..2 the elbows bend"""
    if t<=1:return hangp(t)
    e=t-1;h=hangp(1);a=mix(dict(h),dict(t5.pupp(1)),e);a['shrug']=S_DN+.08*e;dz=v(0,0,.07*math.sin(math.pi*e));a['hip']=v(*a['hip'])+dz;a['legs']={k:(tuple(v(*x[0])+dz),)+tuple(x[1:]) for k,x in a['legs'].items()};return a
def x_pull():
    ts=[ez(i/5) for i in range(5)]+[1+ez(i/12) for i in range(13)];P=[];n=len(ts)
    for t in ts:s=S();rack(s);P.append((norm(dict(pullp(t))),s.p[:]))
    lv=lambda t:.30+.55*t if t<=1 else min(1,.85+.3*(t-1))
    pl=[(n-1,1,0,700)]+[(i,.66*lv(ts[i]),0,2000/11) for i in range(n-2,5,-1)]+[(5,.6,0,250)]+[(i,.6*lv(ts[i]),0,130) for i in range(4,0,-1)]+[(0,.2,0,450)]+[(i,lv(ts[i]),0,130) for i in range(1,5)]+[(5,.9,0,300)]+[(i,lv(ts[i]),0,82) for i in range(6,n-1)]
    out('pull_up',TAB['pull_up'][1][4:6],{('lat',''):1},False,P,[(i,a,b,round(m)) for i,a,b,m in pl])
# ---- face pull, the hands
LR_=.30
def fhand(e):
    a=dict(P_face(e) if 0<e<1 else nc.facep(int(e)));a['arms']=dict(a['arms']);a1=nc.facep(1)
    for k,q in LR:
        r=a['arms'][k];hd=SL((.82,.57,q*.05),a1['arms'][k][2],e);pn=SL((.05,0,-q),a1['arms'][k][3],e);a['arms'][k]=(r[0],r[1],tuple(hd),tuple(pn),1)
    return a
def fclose(s,e):
    a=fhand(e);J=Jp(a);ins={};out_={}
    for k,q in LR:
        r=a['arms'][k];hd=nz(v(*r[2]));pn=nz(v(*r[3])-hd*(hd@v(*r[3])));ta=np.cross(hd,pn)*q;g=J['g'+k]      # ta = thumb side of the fist
        ins[k]=(g-ta*.046,ta);out_[k]=(g,ta)
    m=(ins['L'][0]+ins['R'][0])/2;w=abs(ins['R'][0][2]-m[2]);y=m[1]*.45+1.60*.55;kn=v(m[0]+math.sqrt(max(.004,LR_**2-w*w-(y-m[1])**2)),y,0)
    def strand(pts,r=.0115):
        """braided look: small beads along a smooth curve"""
        P=smooth_path_(pts);L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];n=int(L[-1]/.017);Q=np.column_stack([np.interp(np.linspace(0,L[-1],n+1),L,P[:,i]) for i in range(3)])
        for i in range(n):s.cone(Q[i],Q[i+1],r*1.22,r*.86,mat=4)
    for k,q in LR:
        p,ta=ins[k];g=out_[k][0];strand([kn,kn+(p-kn)*.5,p-ta*.035+(kn-p)*.06,p,g,g+ta*.050]);c=g+ta*.064;s.cone(c-ta*.010,c+ta*.012,.024,.024,mat=3)
    s.cone(kn-v(.012,0,0),kn+v(.022,0,0),.019,.015,mat=3);pu=v(1.30,1.60,0);s.cone(kn,pu,.005,.005,mat=3);return a,{('rdelt',''):1,('rhom',''):2}
def smooth_path_(P,k=3):
    P=np.array(P)
    for _ in range(k):P=np.vstack([P[:1],np.stack([.75*P[:-1]+.25*P[1:],.25*P[:-1]+.75*P[1:]],1).reshape(-1,3)[1:-1],P[-1:]])
    return P
M_['scap_pull_up']=dict(F=scap,mk=0,cam=(0,1.90,.02,.655,12,3),hi=HI,L1=(.20,.7,1,1),ms=(900,2000,1000,500),f=.6,first0=True,K=10)
M_['face_pull-loop2']=dict(F=fclose,mk=0,cam=(.15,1.61,.06,.485,62,20),hi=lambda t:{},L1=(.45,.80,1,1),L2=(.30,.70,1,1),ms=(1300,1000,1800,1000),K=14)
M_['pull_up']=dict(run=x_pull)
ARW['scap_pull_up']=Dw((.37,1.80,.05),(.37,1.64,.05))
if __name__=='__main__':
    A=sys.argv[1:]
    if A[0]=='check':check(A[1:])
    elif A[0]=='st':[still(n) for n in A[1:]]
    elif A[0]=='sheet':sheet(A[2:],A[1])
    elif A[0]=='go':
        for n in A[1:]:
            try:go2(n)
            except Exception as x:import traceback;print('FAIL',n,repr(x),traceback.format_exc().splitlines()[-4:],flush=True)
