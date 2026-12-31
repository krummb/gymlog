"""Loops for machines, bodyweight and mobility (31 Dec): python3 gm.py name ... | check name ..."""
from gl import *
M_={}
def go2(n):
    """d: F(s,e)->pose; cam; hi; L1,L2 levels at (start, halfway, end, in the pause); ms up, hold, down, rest; f = strength on the way back"""
    d=M_[n]
    if 'run' in d:return d['run']()
    F=d['F']() if d.get('mk',1) else d['F'];hi=d.get('hi') or TAB[d.get('of',n)][0](S(),1)[1];k=d.get('K',14);P=[];hi=(lambda i,h=hi:h(i/(k-1))) if callable(hi) else hi
    for i in range(k):s=S();a,_=F(s,ez(i/(k-1)));P.append((norm(dict(a)),s.p[:]))
    L1,L2=d.get('L1',(.9,1,1,1)),d.get('L2',(0,0,0,0));up,hold,down,rest=d.get('ms',(1000,700,2000,350));f=d.get('f',.62);m=k-2
    lv=lambda i,f:(f*PCH(L1,ez(i/(k-1))),f*PCH(L2,ez(i/(k-1))))
    st=(k-1,L1[3],L2[3],hold);lo=[(0,f*L1[0],f*L2[0],rest)]+([(0,.85*L1[0],.85*L2[0],110)] if f<.9 else []);u=[(i,*lv(i,1),up/m) for i in range(1,k-1)];w=[(i,*lv(i,f),down/m) for i in range(k-2,0,-1)]
    out(n,d.get('cam') or TAB[d.get('of',n)][1][4:6],hi,d.get('both',False),P,(lo+u+[st]+w) if d.get('first0') else ([st]+w+lo+u))
STR=dict(L1=(.75,.85,1,1),f=1.)      # stretches: steady light
# --- exercises that already have a picture
def P_hkr(e):
    a0,a1=nc.hkp(0),nc.hkp(1)
    if e in(0,1):return (a0,a1)[int(e)]
    a=mix(a0,a1,e);a['bend']=26*e;a['look']=v(.05,1,0);h=v(*a['hip'])
    for k in'LR':a['legs'][k]=(tuple(h+(v(*lerp(a0,a1,e)['legs'][k][0])-h)),)+tuple(a['legs'][k][1:])
    T_=straight(172)
    for _ in range(6):J=Jp(a);w=v(0,BH_,0);d=J['sR']-v(*a['arms']['R'][0]);d[2]=0;L=np.linalg.norm(J['sR']-v(*a['arms']['R'][0]));dz=(J['sR']-v(*a['arms']['R'][0]))[2];t=math.sqrt(T_*T_-dz*dz);dh=nz(d)*(t-np.linalg.norm(d));a['hip']=v(*a['hip'])+dh;a['legs']={k:(tuple(v(*x[0])+dh),)+tuple(x[1:]) for k,x in a['legs'].items()}
    return a
BH_=nc.BH
def F_ball(s,e):
    r=.275;sx,sy=-.36,.097;a=math.radians(20.3+24.7*e);hip=v(sx+.478*math.cos(a),sy+.478*math.sin(a),0);kn=hip+TH*v(math.cos(a),math.sin(a),0)
    f=lambda A,B_:sy+(.478+TH)*math.sin(math.radians(A))+SH_*.999*math.sin(math.radians(B_));y=f(20.3,20.3)*(1-e)+f(45,-22.4)*e;sb=(y-kn[1])/(SH_*.999);an=kn+SH_*.999*v(math.sqrt(1-sb*sb),sb,0);up=v(-math.cos(a),-math.sin(a),0)
    bc=an[0]+.03*(1-e);s.cone(v(bc,r,0),v(bc,r,.001),r,r,mat=4);ft=SL((-.25,1,0),(.985,-.174,0),e)
    return dict(hip=hip,up=up,fwd=v(up[1],-up[0],0),legs={k:((an[0],an[1],q*.10),(-.6,1,0),tuple(ft)) for k,q in LR},arms={k:((sx+.38,.034,q*.47),(0,.1,q),(1,0,q*.35),D,-.17) for k,q in LR},look=v(-1,.24+.81*e,0)),None
def P_cat(e):
    a0,a1=t5.catp(0),t5.catp(1)
    if e in(0,1):return (a0,a1)[int(e)]
    f0,f1=math.atan2(a0['up'][1],a0['up'][0]),math.atan2(a1['up'][1],a1['up'][0]);wx=.52
    def mk(dc,dx):
        c=f0+(f1-f0)*e+dc;up=v(math.cos(c),math.sin(c),0);a=mix(a0,a1,e);a.update(hip=v(a0['hip'][0]*(1-e)+a1['hip'][0]*e+dx,a0['hip'][1],0),up=up,fwd=v(up[1],-up[0],0),bend=64-89*e,look=SL(a0['look'],SL((.85,-.10,0),(.9,.5,0),.5),2*e) if e<.5 else SL(SL((.85,-.10,0),(.9,.5,0),.5),a1['look'],2*e-1));return a
    x=res(mk,lambda J,dc,dx:[(ang(J['sR'],J['eR'],J['wR'])-(163+5*e))/8,(J['sR'][0]-wx)*4,dx*6],[0,0],.01);return mk(*x)
def P_thr(e):
    if e in(0,1):return nd.thp(int(e))
    a=dict(nd.thp(1));a0=nd.thp(0);a['arms']=dict(a['arms']);a['legs']=dict(a['legs']);a['twist']=50*e;th=math.radians(3+157*e);d=v(-.12*e,math.sin(th),math.cos(th));a['arms']['R']=a0['arms']['R'];J=Jp(a);aim(a,'R',v(0,(.058-J['sR'][1])/.52,1),169)
    a['arms']['L']=((-.5,.4,0),tuple(SL((.3,1,.2),(0,-.7,-.5),e)) if e>.75 else (1,0,0),tuple(d),(0,-math.cos(th),math.sin(th)),-.02);aim(a,'L',d,167);return a
def P_bird(e):
    a0,a1=nc.bdp(0),nc.bdp(1)
    if e in(0,1):return (a0,a1)[int(e)]
    a=mix(a0,a1,e,arms='R',leg=True);r=a['arms']['R'];J=Jp(a);a['arms']['R']=r;h=v(*a['hip']);p,*q=a['legs']['L'];a['legs']['L']=(tuple(p),(1-e,-.5-.5*e,0),tuple(SL((-1,-.20,0),(-.45,-.9,0),e)));return a
def d_trap2():x_t2()
def x_t2():
    o,_,_=LP['trap_bar_deadlift'][0]();k=16;L1,L2=(1,.9,.5,.3),(.70,.85,1,1);lv=lambda i,f:(f*float(np.interp(i/(k-1),(0,.4,.75,1),L1)),f*float(np.interp(i/(k-1),(0,.4,.75,1),L2)));a,b=L1[0],L2[0]
    pl=[(0,.05,.05,350),(0,a/2,b/2,130),(0,a,b,220)]+[(i,*lv(i,1),75) for i in range(1,k-1)]+[(k-1,L1[3],L2[3],180),(k-1,.6*L1[3],.6*L2[3],450)]+[(i,*lv(i,.65),2000/(k-2)) for i in range(k-2,0,-1)];out('trap_bar_deadlift-b',(-138,10),{('quad',''):1,('glute',''):2},True,[x[:2] for x in o],pl)
def P_pup(e):
    a=mixed(t5.pupp)(e)
    if 0<e<1:dz=v(0,0,.07*math.sin(math.pi*e));a['hip']=v(*a['hip'])+dz;a['legs']={k:(tuple(v(*x[0])+dz),)+tuple(x[1:]) for k,x in a['legs'].items()}      # head goes round the bar
    return a
BRP=soft(nb2.brp)
M_.update(
 reverse_fly=dict(F=lambda:E0('reverse_fly',rfp=soft(nc.rfp)),L1=HARDTOP,L2=(.30,.70,1,1)),
 pull_up=dict(F=lambda:E0('pull_up',pupp=P_pup)),
 hanging_knee_raise=dict(F=lambda:E0('hanging_knee_raise',hkp=P_hkr),L1=(.45,.85,1,1)),
 bird_dog=dict(F=lambda:E0('bird_dog',bdp=P_bird),L1=(.25,.75,1,1),ms=(1100,1500,1600,350)),
 ball_leg_curl=dict(F=F_ball,mk=0,L1=(.65,1,1,1),L2=(.75,.85,.9,.9)),
 prone_leg_curl=dict(F=lambda:E0('prone_leg_curl'),L1=(.6,.95,1,1)),
 glute_bridge=dict(F=lambda:E0('glute_bridge'),L1=(.55,.85,1,1)),
 cat_cow=dict(F=lambda:E0('cat_cow',catp=P_cat),cam=(-32,24),ms=(1800,900,1800,900),**STR),
 thoracic_rotation=dict(F=lambda:E0('thoracic_rotation',thp=P_thr),ms=(1800,2000,1800,400),**STR),
 ankle_mobility=dict(F=lambda:E0('ankle_mobility',ankp=mixed(nb2.ankp)),ms=(1200,1200,1200,400),L1=(.45,.75,1,1),f=1.),
 band_ext_rotation=dict(F=lambda:soft(TAB['band_ext_rotation'][0],[("    if e:s.box","    if 1:s.box")],brp=BRP),cam=TAB['band_ext_rotation'][1],L1=(.55,.85,1,1)),
 finger_extension=dict(F=lambda:E0('finger_extension'),cam=TAB['finger_extension'][1],L1=(.45,.85,1,1),ms=(800,900,1600,350)),
)
M_['trap_bar_deadlift-b']=dict(run=x_t2)
def check(ns):
    for n in ns:
        d=M_[n]
        if 'run' in d:continue
        F=d['F']() if d.get('mk',1) else d['F']
        for e in(0,.2,.4,.6,.8,1):s=S();a,_=F(s,e);X,J=pose(B,**norm(dict(a)));print(n,e,'low',round(X[:,1].min()*100,1),{k:int(x) for k,x in meas(J).items()},'hip',np.round(a['hip'],2),'head',J['head'].round(2),flush=True)
Z_=int(os.environ.get('ZP','260'))
def sheet(ns,p,N=int(os.environ.get("NP","7"))):
    """quick look: 7 poses each, no muscles by effort"""
    W=Image.new('RGB',(N*Z_,Z_*len(ns)),(26,29,34))
    for r,n in enumerate(ns):
        d=M_[n];F=d['F']() if d.get('mk',1) else d['F'];hi=d.get('hi') or TAB[d.get('of',n)][0](S(),1)[1];P=[]
        for i in range(N):s=S();a,_=F(s,ez(i/(N-1)));P.append((norm(dict(a)),s.p[:]))
        c_=d.get('cam') or TAB[d.get('of',n)][1][4:6];cam=tuple(c_) if len(c_)==6 else fitall([(a,q,0) for a,q in P],*c_)
        for i,(a,q) in enumerate(P):
            h=hi(i/(N-1)) if callable(hi) else hi;draw('Q',lambda s,e,a=a,q=q:(s.p.__setitem__(slice(None),list(q)) or (a,h)),cam,NOA,True);y=rgba('Q').resize((Z_,Z_));W.paste(y,(i*Z_,r*Z_),y)
    W.save(p)
if __name__=='__main__':
    A=sys.argv[1:]
    if A[0]=='check':check(A[1:] or M_)
    elif A[0]=='sheet':sheet(A[2:],A[1])
    else:
        for n in A:
            try:go2(n)
            except Exception as x:import traceback;print('FAIL',n,repr(x),traceback.format_exc().splitlines()[-4:],flush=True)
