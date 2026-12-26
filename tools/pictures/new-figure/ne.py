"""The paused gym program: 29 exercises, plus db_hip_thrust."""
from nd import *
from nc import hthr
from muscles import SETS
import studio
SETS['sdelt']=['dl'];SETS['brach']=['bra','brr']
def bar(s,c,ax,half,r=.0145):ax=nz(v(*ax));s.cone(c-ax*half,c+ax*half,r,r,mat=3)
def bbx(s,c,half=.66,r=.19):
    bar(s,c,(1,0,0),half+.17,.014)
    for q in(-1,1):cyl(s,c+v(q*half,0,0),(1,0,0),.022,r)
def col(s,x,y,dirx,z=0,h=2.1):
    """cable column behind a pulley at (x,y); dirx = side on which the column stands"""
    s.box(v(x+dirx*.09,h/2,z),v(.04,h/2,.04));s.box(v(x+dirx*.09,.02,z),v(.18,.02,.24));cyl(s,(x+dirx*.02,y,z),(0,0,1),.02,.05)
def rope(s,h1,h2,knot,r=.012):
    for h in(h1,h2):e=h-nz(knot-h)*.055;s.cone(knot,e,r,r,mat=3);s.cone(e,e-nz(knot-h)*.02,.021,.021,mat=3)
def curlpn(d):return (-d[1],d[0],0)
def stand_x(x=0,lean=.0,w=.11,arms=None,y=None):return dict(hip=(x,(1.002 if y is None else y),0),up=nz(v(lean,1,0)),fwd=nz(v(1,-lean,0)),legs={k:((x,.076,q*w),(1,0,0),(1,0,q*.10)) for k,q in LR},arms=arms or {})
def bells(s,cs,ax=(1,0,0),h=.045,r=.045):
    for c in cs.values():dumb(s,c,ax,h,r)
def hang(a,z=.275,deg=171,y0=.75,dx=.0):
    cs={}
    for k,q in LR:a['arms'][k]=((0,0,0),(-1,0,q*.3),D,(0,0,-q),1)
    for k,q in LR:sx=Jp(a)['s'+k][0];cs[k]=togrip(a,k,lambda y,q=q,sx=sx:(sx+dx,y,q*z),y0,deg)
    return cs
# --- floor -----------------------------------------------------------------
@lru_cache(None)
def abwp(e):
    if e:kx=0;h=v(.265,.037+.40,0);t=math.radians(-3);bd=10
    else:h=v(.02,.037+TH*.997,0);t=math.radians(22);bd=8
    up=v(math.cos(t),math.sin(t),0);d=nz(v(.88,-.48,0)) if e else nz(v(.10,-1,0));pn=(d[1],-d[0],0)
    a=dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((-SH_*.999,.052,q*.10),(1,-.4,0),(-1,-.20,0)) for k,q in LR},arms={k:((0,0,0),(0,.4,q),tuple(d),pn,1) for k,q in LR},look=v(.93,.36,0) if e else v(.90,.42,0),bend=bd);cs={}
    for k,q in LR:cs[k]=togrip(a,k,lambda x,q=q:(x,.09,q*.115),1.25 if e else .55,170)
    return a,cs['R'][0]
def abw(s,e):
    a,x=abwp(e);cyl(s,(x,.09,0),(0,0,1),.022,.09);bar(s,v(x,.09,0),(0,0,1),.175,.015);return a,({('abs',''):1,('obl',''):1} if e else {})
AN=.215
@lru_cache(None)
def plankp(kind):
    """0 plank, 1 push-up top, 2 push-up low; ankles fixed at x=0"""
    def mk(t,wx):
        up=v(math.cos(t),math.sin(t),0);fw=v(up[1],-up[0],0);an=v(0,AN,0);h=an+up*(TH+SH_)*.9995
        a=dict(hip=h,up=up,fwd=fw,legs={k:((0,AN,q*.09),tuple(fw),(.30,-.95,0)) for k,q in LR},look=v(.99,.12,0),arms={})
        for k,q in LR:a['arms'][k]=((wx,.037,q*.15),(0,-1,0),(1,0,-q*.10),D,-.12) if kind==0 else ((wx,.034,q*.30),(-1,.75,q*1.0),(1,0,q*.03),D,-.17)
        return a
    if kind==0:x=res(mk,lambda J,t,wx:[(J['eR'][1]-.042)*20,(J['eR'][0]-J['sR'][0])*20],[.10,1.62],.01)
    elif kind==1:x=res(mk,lambda J,t,wx:[(ang(J['sR'],J['eR'],J['wR'])-170)/8,(wx-1.275)*20],[.26,1.275],.01)
    else:x=[PL[0],1.275]
    print('plank kind',kind,np.round(x,3));return mk(*x)
PL=[-.012]
def plk(s,e):return plankp(0),{('abs',''):1,('obl',''):1}
def psh(s,e):return plankp(1 if e else 2),({('pec',''):1,('tri',''):2} if e else {})
# --- barbell and hinge -----------------------------------------------------
@lru_cache(None)
def bsqp(e):
    al=math.radians(43 if e else 5);up=v(math.sin(al),math.cos(al),0);fw=v(up[1],-up[0],0);h=v(-.262,.500,0) if e else v(-.02,.998,0);b=h+up*SQ[0]-fw*SQ[1]
    return dict(hip=h,up=up,fwd=fw,legs={k:((0,.076,q*.17),(1,0,q*.45),(1,0,q*.38)) for k,q in LR},arms={k:(grip(b+v(0,0,q*.37),nz(U+fw*.0+up*.6-fw*.25),fw),(-.7,-1,q*.35),tuple(nz(v(0,1,0)+up*.6-fw*.25)),tuple(fw),1) for k,q in LR},look=v(.22,.97,0),soft=[(v(x,1.41,.05),.055,120) for x in(-.207,.207)]),b
SQ=[.500,.086]
def bsq(s,e):a,b=bsqp(e);plates(s,b,.68,.19);return a,({('quad',''):1,('glute',''):1} if e else {})
@lru_cache(None)
def hingep(e,T,kind):
    if e:
        t=math.radians(T);up=v(math.cos(t),math.sin(t),0);x=-.215;h=v(x,.076+math.sqrt(legd(157)**2-x*x),0)
    else:up=nz(v(.03,1,0));h=v(-.025,1.002,0)
    z,bx={'bb':(.25,.112),'db':(.165,.128)}[kind]
    a=dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((0,.076,q*.115),(1,0,q*.05),(1,0,q*.08)) for k,q in LR},arms={k:((0,0,0),(-.6,0,q),D,(-1,0,0),1) for k,q in LR},look=v(.66,.75,0) if e else None);cs={}
    bx+=0 if e else .022
    for _ in range(3):
        for k,q in LR:cs[k]=togrip(a,k,lambda y,q=q:(bx,y,q*z),.45 if e else .83,171)
        X=pose(B,fine=True,**a)[0];m=W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('upperleg','lowerleg'))]].sum(1)>.7;bx-=np.hypot(X[m,0]-bx,X[m,1]-cs['R'][1]).min()-(.0145 if kind=='bb' else .045)-.003
    return a,cs
def brdl(s,e):a,cs=hingep(e,22,'bb');b=(cs['L']+cs['R'])/2;plates(s,b,.68,.19);return a,({('ham',''):1,('glute',''):1,('erec',''):2} if e else {})
def drdl(s,e):a,cs=hingep(e,16,'db');bells(s,cs,(0,0,1),.042,.045);return a,({('ham',''):1,('glute',''):1,('erec',''):2} if e else {})
@lru_cache(None)
def pthp(e):
    if e:t=math.radians(24);up=v(math.cos(t),math.sin(t),0);x=-.27;h=v(x,.076+math.sqrt(legd(152)**2-x*x-.05**2),0)
    else:up=nz(v(-.01,1,0));h=v(.0,.992,0)
    a=dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((0,.076,q*.17),(1,0,q*.1),(1,0,q*.15)) for k,q in LR},arms={k:((0,0,0),(-.2,.1,q),(-.35,-.9,-q*.1) if e else (.05,-1,-q*.1),(0,0,-q),1) for k,q in LR},look=v(.62,.78,0) if e else None)
    for k,q in LR:aim(a,k,v(-.42,-.90,-q*.30) if e else v(.20,-1,-q*.31),169)
    return a
def pth(s,e):
    a=pthp(e);J=Jp(a);m=(J['gL']+J['gR'])/2;p=v(-1.0,.22,0);k=m+nz(p-m)*.16;rope(s,J['gL'],J['gR'],k);cab(s,k,p);col(s,-1.0,.22,-1,h=1.9);return a,({('glute',''):1,('ham',''):1} if e else {})
@lru_cache(None)
def tbp(e):
    hz=.285;gx=.050;gy=.285 if e else None
    def mk(kn_,T):
        sk=math.radians(17);kn=v(0,.076,0)+SH_*v(math.sin(sk),math.cos(sk),0);a_=math.radians(270-17-kn_);h=kn+TH*v(math.cos(a_),math.sin(a_),0);t=math.radians(T);up=v(math.cos(t),math.sin(t),0)
        return dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((0,.076,q*.12),(1,0,q*.15),(1,0,q*.12)) for k,q in LR},arms={k:(grip(v(gx,gy,q*hz),D,(0,0,-q)),(-1,0,q*.3),D,(0,0,-q),1) for k,q in LR},look=v(.50,.86,0))
    if e:
        x=res(mk,lambda J,a,b:[(ang(J['sR'],J['eR'],J['wR'])-171)/10+30*np.linalg.norm(J['gR']-v(gx,gy,hz)),(J['sR'][0]-gx-.02)*8,(a-93)/8],[93,42],.01);print('trap bar knee, trunk',x.round(1));return mk(*x),gy
    a=stand_x(0,.02,.12);cs=hang(a,hz,171,.80,.02);return a,cs['R'][1]
def tbar(s,e):
    a,gy=tbp(e);y=gy-.070;x0=.050;R=.014
    P=[v(x0-.33,y,-.28),v(x0-.33,y,.28),v(x0,y,.60),v(x0+.33,y,.28),v(x0+.33,y,-.28),v(x0,y,-.60)]
    for i in range(6):s.cone(P[i],P[(i+1)%6],R,R,mat=3)
    for q in(-1,1):
        s.cone(v(x0,y,q*.60),v(x0,y,q*.86),R,R,mat=3);cyl(s,v(x0,y,q*.70),(0,0,1),.022,.19);g=v(x0,gy,q*.285);s.cone(g-v(.075,0,0),g+v(.075,0,0),.0145,.0145,mat=3)
        for i in(-1,1):s.cone(g+v(i*.075,0,0),v(x0+i*.13,y,q*.285+0),.011,.011,mat=3);s.cone(v(x0+i*.13,y,q*.285),v(x0+i*.33,y,q*.28),.011,.011,mat=3)
    return a,({('quad',''):1,('glute',''):1} if e else {})
# --- lunges ----------------------------------------------------------------
@lru_cache(None)
def lunp(kind):
    """0 low, 1 split squat top, 2 standing"""
    fx=.30
    if kind==2:
        a=stand_x(fx,.02,.10);cs=hang(a);return a,cs
    h=v(-.125,.535,0) if kind==0 else v(-.150,.835,0);up=nz(v(.10,.995,0))
    a=dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={'R':((fx,.076,.10),(1,.2,0),(1,0,.05)),'L':((-.735,.212,-.10),(.5,-1,0),(.52,-.85,0))},arms={},look=v(.05,1,0));return a,hang(a,.275,171,.40 if kind==0 else .7)
def lun(low,top):
    def f(s,e):a,cs=lunp(low if e else top);bells(s,cs);return a,({('quad','R'):1,('glute','R'):1} if e else {})
    return f
BXS=.42
@lru_cache(None)
def stpp(e):
    R=((.36,BXS+.076,.10),(1,0,0),(1,0,.05))
    if e:a=dict(hip=v(.335,BXS+.076+legd(172),0),up=nz(v(.02,1,0)),fwd=nz(v(1,-.02,0)),legs={'R':R,'L':((.06,.575,-.10),(1,.1,0),(.85,-.52,0))},arms={})
    else:up=nz(v(.24,.97,0));a=dict(hip=v(.0,.997,0),up=up,fwd=v(up[1],-up[0],0),legs={'R':R,'L':((-.14,.082,-.10),(1,0,0),(1,-.02,0))},arms={},look=v(.10,1,0))
    return a,hang(a,.275,171,1.1 if e else .75)
def stp(s,e):
    a,cs=stpp(e);bells(s,cs);s.box(v(.40,BXS-.03,0),v(.21,.03,.24),.02)
    for x in(.25,.55):
        for z in(-.18,.18):s.box(v(x,(BXS-.06)/2,z),v(.022,(BXS-.06)/2,.022),mat=3)
    return a,({('quad','R'):1,('glute','R'):1} if e else {})
@lru_cache(None)
def farp():
    a=dict(hip=v(.0,.985,0),up=nz(v(.03,1,0)),fwd=nz(v(1,-.03,0)),legs={'R':((.215,.092,.09),(1,0,0),(.97,.18,.03)),'L':((-.255,.178,-.09),(1,0,0),(.80,-.60,0))},arms={});return a,hang(a,.285,172)
def far(s,e):a,cs=farp();bells(s,cs,(1,0,0),.055,.062);return a,{('flex',''):1,('ext',''):1,('trap',''):2}
# --- cables and arms -------------------------------------------------------
def two(a,ue,de,pn,pole=None):
    a['arms']={k:((.3,1.1,q*.2),(-1,0,0),D,(0,0,-q),1) for k,q in LR}
    for k,q in LR:
        d=nz(v(*de(q)));a['arms'][k]=((.3,1.1,q*.2),(-1,0,0),tuple(d),tuple(pn(q,d)),1);put(a,k,v(*ue(q)),d)
    return a
@lru_cache(None)
def cucp(e):
    a=stand_x(0,-.01,.12);t=math.radians(56 if e else -80);return two(a,lambda q:(.04,-1,q*.02),lambda q:(math.cos(t),math.sin(t),q*.03),lambda q,d:curlpn(d))
def cuc(s,e):
    a=cucp(e);J=Jp(a);m=(J['gL']+J['gR'])/2;bar(s,m,(0,0,1),.29,.015);p=v(.98,.14,0);cab(s,m,p);col(s,.98,.14,1);return a,({('bi',''):1} if e else {})
@lru_cache(None)
def hamp(e):
    a=stand_x(0,-.01,.12);t=math.radians(54 if e else -86);return two(a,lambda q:(.03,-1,q*.08),lambda q:(math.cos(t),math.sin(t),q*.06),lambda q,d:(0,0,-q))
def hamc(s,e):
    a=hamp(e);J=Jp(a);t=math.radians(54 if e else -86)
    for k in'LR':dumb(s,J['g'+k],(-math.sin(t),math.cos(t),0),.045,.045)
    return a,({('bi',''):1,('brach',''):1} if e else {})
@lru_cache(None)
def icup(e):
    b=math.radians(50);up=v(-math.cos(b),math.sin(b),0);fw=v(up[1],-up[0],0);h=v(0,.525,0);t=math.radians(52 if e else -86)
    a=dict(hip=h,up=up,fwd=fw,legs={k:((.46,.076,q*.19),(1,1,0),(1,0,q*.15)) for k,q in LR},arms={},look=v(-.45,.89,0));return two(a,lambda q:(.02,-1,q*.12),lambda q:(math.cos(t),math.sin(t),q*.08),lambda q,d:curlpn(d)),h,up,fw
def icu(s,e):
    a,h,up,fw=icup(e);J=Jp(a);bells(s,{k:J['g'+k] for k in'LR'},(0,0,1),.042,.045)
    p=h+up*.36-fw*.122;s.box(p,v(.40,.032,.135),.025,X=up,Y=fw);s.box(v(.09,.402,0),v(.17,.035,.145),.025);s.cone(p+up*.1,v(-.55,.04,0),.024,.024,mat=2);s.cone(v(.08,.37,0),v(.10,.04,0),.026,.026,mat=2);s.box(v(-.22,.02,0),v(.40,.02,.03),mat=3)
    for x in(-.60,.14):s.box(v(x,.02,0),v(.03,.02,.22),mat=3)
    return a,({('bi',''):1} if e else {})
@lru_cache(None)
def tpdp(e):
    a=stand_x(0,.13,.11,y=1.0);t=math.radians(-80 if e else 4);return two(a,lambda q:(.06,-1,-q*.02),lambda q:(math.cos(t),math.sin(t),q*(-.10 if e else -.40)),lambda q,d:(0,0,-q))
def tpd(s,e):
    a=tpdp(e);J=Jp(a);m=(J['gL']+J['gR'])/2;p=v(.62,2.08,0);k=m+nz(p-m)*.20;rope(s,J['gL'],J['gR'],k);cab(s,k,p);col(s,.62,2.08,1,h=2.2);return a,({('tri',''):1} if e else {})
@lru_cache(None)
def oxtp(e):
    up=nz(v(.26,.966,0));a=dict(hip=v(.02,.955,0),up=up,fwd=v(up[1],-up[0],0),legs={'R':((.27,.076,.10),(1,0,0),(1,0,.05)),'L':((-.33,.178,-.10),(1,0,0),(.80,-.60,0))},arms={},look=v(.20,.98,0))
    b=52;t=math.radians(b+180-(171 if e else 72));u=v(math.cos(math.radians(b)),math.sin(math.radians(b)),0);return two(a,lambda q:tuple(u-v(0,0,q*.20)),lambda q:(math.cos(t),math.sin(t),-q*(.22 if e else .16)),lambda q,d:(0,0,-q))
def oxt(s,e):
    a=oxtp(e);J=Jp(a);m=(J['gL']+J['gR'])/2;p=v(-.92,1.72,0);k=m+nz(p-m)*.18;rope(s,J['gL'],J['gR'],k);cab(s,k,p);col(s,-.92,1.72,-1,h=2.1);return a,({('tri',''):1} if e else {})
@lru_cache(None)
def ccrp(e):
    up=nz(v(.34,.94,0)) if e else nz(v(.20,.98,0));h=v(-.02,.037+TH*.998,0);lk=nz(v(.86,-.50,0)) if e else nz(v(.30,.95,0));f=v(lk[1],-lk[0],0)
    a=dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((-.02-SH_*.999,.052,q*.10),(1,-.4,0),(-1,-.20,0)) for k,q in LR},arms={k:((.3,1.3,q*.1),(1,0,0),tuple(lk),(0,0,-q),1) for k,q in LR},look=lk,bend=58 if e else 6)
    H=Jp(a)['head']
    for k,q in LR:a['arms'][k]=(tuple(H+f*.105-lk*CR[0]+v(0,0,q*.105)),tuple(f-lk*1.1+v(0,0,q*.5)),tuple(lk+f*.1),(0,0,-q),1)
    return a,lk
CR=[-.01]
def ccr(s,e):
    a,lk=ccrp(e);J=Jp(a);m=(J['gL']+J['gR'])/2;p=v(.86,2.06,0);k=m+nz(p-m)*.26;rope(s,J['gL'],J['gR'],k);cab(s,k,p);col(s,.86,2.06,1,h=2.2);return a,({('abs',''):1,('obl',''):2} if e else {})
@lru_cache(None)
def oacp(e):
    a=dict(hip=(0,BT+.085,0),up=v(-.01,1,0),fwd=(1,0,0),legs={k:((.46,.076,q*.17),(1,1,0),(1,0,q*.12)) for k,q in LR},arms={'L':((.30,.665,-.13),(-.6,-.8,-.9),(1,-.05,0),D,-.05),'R':((.085,.765,.185),(-1,-.2,.22),(1,-.10,-.05),(0,0,-1),1)})
    if not e:aim(a,'R',v(1,-.42,-.10),170)
    return a
def oac(s,e):
    a=oacp(e);c=Jp(a)['gR'];p=v(1.22,.50,.12);k=c+nz(p-c)*.13
    s.cone(c-v(0,.055,0),c+v(0,.055,0),.013,.013,mat=3)
    for q in(-1,1):s.cone(c+v(0,q*.055,0),k,.007,.007,mat=3)
    cab(s,k,p);col(s,1.22,.50,1,z=.12,h=1.7);benchx(s,-.26,.26,BT,.15);return a,({('lat','R'):1,('rhom','R'):1} if e else {})
def stand_z(w=.13,st=0):return dict(hip=(0,1.0,0),up=U,fwd=Z3,legs={k:((q*w,.076,0),(q*.1,0,1),(q*.15,0,1)) for k,q in RL},arms={})
@lru_cache(None)
def lrp(e):
    a=stand_z();a['arms']={k:((q*.6,1.4,.1),(0,0,-1),U,Z3,1) for k,q in RL};a['up']=nz(v(0,1,.06));a['fwd']=nz(v(0,-.06,1));a['look']=U
    for k,q in RL:
        a['arms'][k]=((q*.6,1.4,.1),(0,.3,-1) if e else (0,0,-1),(q,-.06,.16) if e else (q*.10,-1,.08),D if e else (-q,0,0),1);aim(a,k,v(q,.005,.13) if e else v(q*.20,-1,.05),160)
    return a
def lr(s,e):a=lrp(e);J=Jp(a);bells(s,{k:J['g'+k] for k in'LR'},(0,0,1),.042,.045);return a,({('sdelt',''):1} if e else {})
@lru_cache(None)
def clp(e):
    a=stand_z();a['up']=nz(v(-.04,1,0));a['fwd']=Z3;a['look']=U;h=v(*a['hip']);a['arms']={'L':(tuple(h+v(.185,.130,.045)),(1,.3,-.5),tuple(nz(v(-.55,-.55,.62))),(-.9,0,-.3),.12),'R':((-.6,1.4,.1),(0,.3,-1),(-1,-.05,.14),D,1) if e else ((-.1,.9,.2),(-1,0,-.6),(.30,-1,.10),(0,0,-1),1)}
    aim(a,'R',v(-1,.005,.13) if e else v(-.10,-1,.24),161 if e else 158);return a
def cl(s,e):
    a=clp(e);g=Jp(a)['gR'];p=v(.90,.14,.22);d=nz(p-g);k=g+d*.12;hd=nz(v(*a['arms']['R'][2]));ax=nz(np.cross(hd,v(*a['arms']['R'][3])))
    s.cone(g-ax*.055,g+ax*.055,.013,.013,mat=3)
    for q in(-1,1):s.cone(g+ax*q*.055,k,.007,.007,mat=3)
    cab(s,k,p);col(s,.90,.14,1,z=.22);return a,({('sdelt','R'):1} if e else {})
@lru_cache(None)
def flyp(e):
    up=nz(v(0,1,.12));a=dict(hip=(0,.975,0),up=up,fwd=v(0,-up[2],up[1]),legs={'R':((-.10,.076,.22),(0,0,1),(-.08,0,1)),'L':((.11,.142,-.26),(0,0,1),(.1,-.40,1))},arms={},look=v(0,1,.03))
    a['arms']={k:((q*.6,1.4,.1),(0,0,-1),U,Z3,1) for k,q in RL}
    for k,q in RL:a['arms'][k]=((q*.3,1.3,.4),(q,.15,-.2) if e else (q*.1,-.25,-1),(-q*.45,-.02,.9) if e else (q*.85,.03,.55),(-q*.9,0,-.45) if e else (-q*.5,0,.85),1);aim(a,k,v(-q*.27,-.30,.92) if e else v(q*.97,-.05,.18),148 if e else 152)
    return a
def fly(s,e):
    a=flyp(e);J=Jp(a)
    for k,q in RL:
        g=J['g'+k];p=v(q*1.02,1.30,-.12);d=nz(p-g);s.cone(g-v(0,.055,0),g+v(0,.055,0),.013,.013,mat=3)
        for i in(-1,1):s.cone(g+v(0,i*.055,0),g+d*.11,.007,.007,mat=3)
        cab(s,g+d*.11,p);s.box(v(q*1.11,1.0,-.12),v(.04,1.0,.04));s.box(v(q*1.11,.02,-.12),v(.18,.02,.22));cyl(s,(q*1.04,1.32,-.12),(0,0,1),.02,.05)
    return a,({('pec',''):1} if e else {})
@lru_cache(None)
def ohpp(e):
    a=stand_z(.12);a['look']=U;g=.275 if e else .29
    for k,q in RL:a['arms'][k]=((q*g,1.5,.1),(q*.45,-1,.40) if not e else (q,-.2,.2),(0,.71,-.71) if not e else U,(0,.71,.71) if not e else Z3,1)
    if e:
        for k,q in RL:y=togrip(a,k,lambda y,q=q:(q*g,y,.012),2.08,171)[1]
        return a,v(0,y,.012)
    b=v(0,1.52,.15)
    for k,q in RL:r=a['arms'][k];a['arms'][k]=(grip(b+v(q*g,0,0),r[2],r[3]),)+r[1:]
    return a,b
def ohp(s,e):a,b=ohpp(e);bbx(s,b);return a,({('delt',''):1,('tri',''):2} if e else {})
# --- hanging and support ---------------------------------------------------
@lru_cache(None)
def chp(e):
    zb=-.175 if e else -.02;pn=(0,0,-1);g=.205
    def mk(hy):return dict(hip=(0,hy,zb),up=nz(v(0,1,.10 if e else -.02))*v(1,1,-1 if e else 1),fwd=Z3,legs={k:((q*.07,hy-.87,zb-.24),(q*.05,0,1),(0,-.80,.60)) for k,q in RL},arms={k:(grip((q*g,BY,0),U,pn),(q*.35,-1,.55 if e else .1),U,pn,1) for k,q in RL},look=(0,1,-.10 if e else 0))
    if e:return mk(CHY[0])
    return mk(res(mk,lambda J,hy:[(ang(J['sR'],J['eR'],J['wR'])-171)/8+20*np.linalg.norm(J['gR']-v(-g,BY,0))],[1.10],.01)[0])
CHY=[1.752]
def rig(s):
    bar(s,v(0,BY,0),(1,0,0),.70)
    for q in(-1,1):s.box(v(q*.72,1.19,0),v(.03,1.19,.03));s.box(v(q*.72,.02,0),v(.04,.02,.25))
def chn(s,e):rig(s);return chp(e),({('lat',''):1,('bi',''):1} if e else {})
def footbell(s,a,fw,dy=.085):
    """dumbbell held between the feet: the upper end rests on top of the feet"""
    J=Jp(a);c=(J['aL']+J['aR'])/2+v(*fw)*.095-v(0,dy,0);dumb(s,c,U,.055,.062)
@lru_cache(None)
def wpp(e):
    a=dict(pupp(e));a['legs']={k:((r[0][0]*1.15,)+tuple(r[0][1:]),r[1],r[2]) for k,r in a['legs'].items()};return a
def wpu(s,e):rig(s);a=wpp(e);footbell(s,a,(0,0,-1));return a,({('lat',''):1} if e else {})
DBY=1.16
@lru_cache(None)
def dipp(e):
    lean=20 if e else 8;t=math.radians(lean);up=v(math.sin(t),math.cos(t),0);fw=v(up[1],-up[0],0);zb=.265
    def mk(hx,hy):
        h=v(hx,hy,0)
        return dict(hip=h,up=up,fwd=fw,legs={k:((hx-.36,hy-.60,q*.085),(1,-.6,0),(-.55,-.83,0)) for k,q in LR},arms={k:(grip((0,DBY,q*zb),(0,-.5,q*.85),(0,-.85,-q*.5)),(-1,0,q*.25),(0,-.5,q*.85),(0,-.85,-q*.5),1) for k,q in LR},look=v(.12,.99,0))
    if e:x=res(mk,lambda J,hx,hy:[(J['sR'][1]-J['eR'][1]-.005)*20,(ang(J['sR'],J['eR'],J['wR'])-88)/8,30*np.linalg.norm(J['gR']-v(0,DBY,zb))],[.02,1.05],.01)
    else:x=res(mk,lambda J,hx,hy:[(ang(J['sR'],J['eR'],J['wR'])-171)/8+30*np.linalg.norm(J['gR']-v(0,DBY,zb)),(J['sR'][0]-.02)*10],[-.05,1.27],.01)
    return mk(*x)
def dbars(s):
    for q in(-1,1):
        s.cone(v(-.54,DBY,q*.265),v(.42,DBY,q*.265),.019,.019,mat=3)
        for x in(-.54,.42):s.box(v(x,DBY/2,q*.265),v(.024,DBY/2,.024));
        s.box(v(-.06,.02,q*.265),v(.58,.02,.035))
def dip(w):
    def f(s,e):
        dbars(s);a=dipp(e)
        if w:footbell(s,a,(-.35,-.05,0),.025)
        return a,({('tri',''):1,('pec',''):1} if e else {})
    return f
IB=.95
@lru_cache(None)
def irp(e):
    an=v(0,.085,0);zb=.30
    def mk(th):
        up=v(-math.cos(th),math.sin(th),0);fw=v(up[1],-up[0],0);h=an+up*(TH+SH_)*.9985
        return dict(hip=h,up=up,fwd=fw,legs={k:((0,.085,q*.09),tuple(fw),tuple(fw+v(.12,0,0))) for k,q in LR},arms={k:(grip((IX[0],IB,q*zb),U if not e else (-.1,1,0),(1,0,0)),(-.25,-1,q*.8),U if not e else (-.1,1,0),(1,0,0),1) for k,q in LR},look=up)
    if e:return mk(IX[1])
    return mk(res(mk,lambda J,th:[(ang(J['sR'],J['eR'],J['wR'])-170)/8+30*np.linalg.norm(J['gR']-v(IX[0],IB,zb))],[.28],.01)[0])
IX=[-.925,math.radians(35.4)]
def irw(s,e):
    bar(s,v(IX[0],IB,0),(0,0,1),.84)
    for q in(-1,1):s.box(v(IX[0]+.045,.75,q*.78),v(.03,.75,.03));s.box(v(IX[0]+.045,.02,q*.78),v(.25,.02,.04))
    return irp(e),({('lat',''):1,('rhom',''):1,('rdelt',''):1} if e else {})
@lru_cache(None)
def dhtp(e):
    a=dict(hthr(studio.S(),e)[0]);h,up,fw=a['hip'],a['up'],a['fwd'];b=h+fw*.190+up*.045
    a['arms']={k:(tuple(b+v(0,0,q*.225)-v(0,0,0)+fw*.015-v(.10,0,0)),(-.6,-.1,q),(1,-.12,-q*.25),tuple(nz(-fw*.6-v(0,0,q*.8))),.55) for k,q in LR};return a,b
def dht(s,e):
    a,b=dhtp(e);dumb(s,b,(0,0,1),.075,.075);s.box(v(-.485,.355,0),v(.14,.04,.42),.025)
    for q in(-1,1):s.box(v(-.485,.16,q*.32),v(.03,.16,.03),mat=3);s.box(v(-.485,.02,q*.32),v(.16,.02,.03),mat=3)
    return a,({('glute',''):1} if e else {})
def lcm(s,e):
    """lying leg curl machine: pad on the back of the ankles, just above the heels"""
    hy=.614;t=math.radians(92 if e else 9);kn=v(TH*.999,hy,0);d=v(math.cos(t),math.sin(t),0);n=v(-d[1],d[0],0);an=kn+d*SH_*.999
    a=dict(hip=(0,hy,0),up=(-1,0,0),fwd=(0,-1,0),legs={k:((an[0],an[1],q*.10),(.3,-1,0),tuple(-n)) for k,q in RL},arms={k:(grip((-.76,.40,q*.235),(-.35,-1,0),(0,0,-q)),(-.1,-.3,q),(-.35,-1,0),(0,0,-q),1) for k,q in RL},look=v(-1,.42,0))
    s.box(v(-.25,.435,0),v(.62,.04,.145),.025)
    for x in(-.72,.30):s.box(v(x,.20,0),v(.03,.20,.03),mat=3);s.box(v(x,.02,0),v(.03,.02,.24),mat=3)
    s.box(v(-.10,.02,0),v(.62,.02,.03),mat=3)
    for q in(-1,1):s.cone(v(-.76,.33,q*.235),v(-.76,.47,q*.235),.014,.014,mat=3);s.cone(v(-.76,.36,q*.235),v(-.72,.36,0),.013,.013,mat=3)
    r=an-d*.050+n*.080;z=-.215;pv=kn+v(0,0,z);cyl(s,pv,(0,0,1),.02,.055,3);s.cone(pv,r+v(0,0,z),.018,.018,mat=2);s.cone(r+v(0,0,.18),r+v(0,0,z),.012,.012,mat=3)
    for q in(-1,1):s.cone(r+v(0,0,q*.10-.06),r+v(0,0,q*.10+.06),.040,.040,mat=3)
    s.cone(pv-v(0,0,.02),v(.30,.05,z-.02),.022,.022,mat=2);s.box(v(.30,.02,z-.02),v(.16,.02,.03),mat=3)
    return a,({('ham',''):1} if e else {})
def gpr(s,e):
    """glute press machine, standing, right leg pushes a plate back"""
    t=math.radians(51);up=v(math.cos(t),math.sin(t),0);fw=v(up[1],-up[0],0);h=v(-.05,.985,0);A=math.radians
    th,sh=((-25,65) if not e else (GP[0],GP[0]+GP[1]));dr=lambda b:v(-math.sin(A(b)),-math.cos(A(b)),0)
    kn=h+dr(th)*TH*.999;d=dr(sh);an=kn+d*SH_*.999;ft=v(-d[1],d[0],0);p=h+up*.35+fw*.172
    a=dict(hip=h,up=up,fwd=fw,legs={'R':((an[0],an[1],.11),tuple(ft),tuple(ft)),'L':((0,.076,-.11),(1,0,0),(1,0,0))},arms={k:(grip((.56,1.10,q*.23),(.75,-.66,0),(0,0,-q)),(-.5,-1,q*.5),(.75,-.66,0),(0,0,-q),1) for k,q in LR},look=v(.80,.60,0))
    s.box(p,v(.17,.035,.135),.03,X=up,Y=fw);s.cone(p+fw*.03,v(.47,.80,0),.026,.026,mat=2);s.box(v(.47,.42,0),v(.035,.42,.035));s.box(v(.47,.02,0),v(.18,.02,.28),mat=3)
    hx=nz(v(.66,.75,0))
    for q in(-1,1):g=v(.56,1.10,q*.23);s.cone(g-hx*.06,g+hx*.06,.015,.015,mat=3);s.cone(g-hx*.06,v(.47,.80,0),.013,.013,mat=3)
    c=an+d*.092+ft*.055+v(0,0,.11);s.box(c,v(.15,.014,.085),.01,X=ft,Y=d);pv=v(-.30,1.18,-.34);r=c+d*.02;s.cone(r,v(r[0],r[1],-.34),.018,.018,mat=2);s.cone(v(r[0],r[1],-.34),pv,.022,.022,mat=2);cyl(s,pv,(0,0,1),.03,.06,3)
    s.box(v(-.30,.60,-.40),v(.035,.60,.03));s.box(v(.08,.02,-.40),v(.55,.02,.035),mat=3)
    return a,({('glute','R'):1} if e else {})
GP=[52,17]
studio.FRONT|={'glute_bridge','ham_curl','db_hip_thrust','incline_db_curl','db_step_up','inverted_row','dips','weighted_dips'}
NE=dict(ab_wheel=(abw,(.44,.38,0,1.10,30,2),Dw((.60,.72,0),(1.0,.62,0),-6,True),0),plank=(plk,(.98,.26,0,1.12,24,8),NOA,1),push_up=(psh,(.80,.34,0,1.0,46,4),Dw((.70,.86,0),(.70,.58,0),0,True),0),
 back_squat=(bsq,(0,.90,0,1.10,36,8),Dw((.98,1.25,0),(.98,.80,0),0,True),0),barbell_rdl=(brdl,(0,.88,0,1.08,-34,9),Dw((1.0,1.05,0),(1.0,.62,0),0,True),0),db_rdl=(drdl,(0,.88,0,1.06,-30,8),Dw((.62,1.00,0),(.62,.52,0),0,True),0),
 cable_pull_through=(pth,(-.32,.92,0,1.14,-28,8),Dw((-.52,1.32,0),(-.12,1.42,0),0,True),0),trap_bar_deadlift=(tbar,(.05,.86,0,1.10,38,12),Dw((1.0,1.05,0),(1.0,.63,0),0,True),0),
 db_reverse_lunge=(lun(0,2),(-.10,.88,0,1.08,16,6),Dw((-.05,-.02,.16),(-.46,-.02,.16)),0),db_split_squat=(lun(0,1),(-.14,.80,0,1.04,16,6),Dw((.62,1.02,0),(.62,.62,0),0,True),0),db_step_up=(stp,(.16,1.12,0,1.24,-18,6),Dw((.78,.75,0),(.78,1.20,0)),0),farmers_carry=(far,(0,.92,0,1.02,36,7),Dw((.36,.55,.2),(.74,.55,.2)),1),
 cable_curl=(cuc,(.40,1.04,0,1.18,28,6),Dw((.60,.82,0),(.52,1.34,0),14),0),hammer_curl=(hamc,(.04,.93,0,1.02,38,6),Dw((.50,.80,.2),(.46,1.26,.2),14),0),incline_db_curl=(icu,(-.04,.66,0,.92,30,9),Dw((.66,.74,0),(.54,1.18,0),14),0),
 triceps_pushdown=(tpd,(.18,1.10,0,1.20,-24,6),Dw((.62,1.22,0),(.46,.86,0),-12),0),overhead_triceps_ext=(oxt,(-.12,1.14,0,1.24,-26,5),Dw((.10,2.16,0),(.62,2.22,0),-14),0),cable_crunch=(ccr,(.12,1.02,0,1.20,22,6),Dw((.46,1.52,0),(.60,1.02,0),-16),0),
 one_arm_cable_row=(oac,(.48,.72,0,1.14,-34,9),Dw((.60,1.02,.2),(.20,1.02,.2)),0),lateral_raise=(lr,(0,.95,0,1.06,20,19),lambda c,n:Aw(c,(.50,.86,.1),(.80,1.24,.1),12)+Aw(c,(-.50,.86,.1),(-.80,1.24,.1),-12),0),cable_lateral=(cl,(.14,.98,0,1.18,-16,19),lambda c,n:Aw(c,(-.42,.80,.1),(-.76,1.22,.1),-12),0),
 cable_fly=(fly,(0,.98,0,1.28,8,13),lambda c,n:Aw(c,(.72,1.12,.30),(.32,1.06,.62),12)+Aw(c,(-.72,1.12,.30),(-.32,1.06,.62),-12),0),overhead_press=(ohp,(0,1.18,0,1.28,24,5),Dw((.44,1.62,0),(.44,1.96,0)),0),
 chin_up=(chn,(0,1.32,0,1.38,28,3),Dw((.50,1.45,0),(.50,1.90,0)),0),weighted_pull_up=(wpu,(0,1.30,0,1.40,18,3),Dw((.52,1.45,0),(.52,1.90,0)),0),dips=(dip(0),(-.02,1.02,0,1.14,26,6),Dw((.56,1.62,0),(.56,1.28,0),0,True),0),weighted_dips=(dip(1),(-.02,1.02,0,1.14,26,6),Dw((.56,1.62,0),(.56,1.28,0),0,True),0),
 glute_bridge=(gpr,(-.18,.88,0,1.08,-30,6),Dw((-.40,.12,.11),(-.90,.32,.11),-8),0),
 ham_curl=(lcm,(.10,.62,0,1.10,16,10),Dw((1.10,.74,.1),(.72,1.20,.1),20),0),
 inverted_row=(irw,(-.70,.62,0,1.08,-52,3),Dw((-.28,1.06,0),(-.28,1.40,0)),0),db_hip_thrust=(dht,(-.04,.46,0,.90,-26,1),Dw((0,.80,0),(0,1.02,0)),0))
low=lambda X,J,r:('trunk',mn(X,TRK),'feet',mn(X,FEET),'torso',round(math.degrees(math.asin(np.clip(J_up(J),-1,1)))))
def gapline(X,m,c,r):return round((np.hypot(X[m,0]-c[0],X[m,1]-c[1]).min()-r)*100,1)
LEG=reg('upperleg','lowerleg')
CK={n:low for n in NE}
CK['back_squat']=lambda X,J,r:('bar-body gap',gapline(X,TRK|HEAD|reg('neck','clavicle'),bsqp(1)[1],.0145),'bar x',bsqp(1)[1].round(3),'outline gap',gapline(r[0][0],TRK|HEAD|reg('neck','clavicle'),bsqp(0)[1],.0145))
CK['barbell_rdl']=lambda X,J,r:('bar-leg gap',gapline(X,LEG,hingep(1,22,'bb')[1]['R'],.0145),'bar y',hingep(1,22,'bb')[1]['R'].round(3),'knee y',J['kR'].round(3),'start gap',gapline(r[0][0],LEG,hingep(0,22,'bb')[1]['R'],.0145))
CK['db_rdl']=lambda X,J,r:('db-leg gap',gapline(X,LEG,hingep(1,16,'db')[1]['R'],.045),hingep(1,16,'db')[1]['R'].round(3),'start',gapline(r[0][0],LEG,hingep(0,16,'db')[1]['R'],.045))
CK['ham_curl']=lambda X,J,r:('bench .475 trunk',mn(X,TRK),'head',mn(X,HEAD))
CK['chin_up']=CK['weighted_pull_up']=lambda X,J,r:('chin-bar',round((X[HEAD,1].min()-BY)*100-1.45,1),'feet',mn(X,FEET),'start feet',mn(r[0][0],FEET))
CK['dips']=CK['weighted_dips']=lambda X,J,r:('sh-elbow y',J['sR'][1].round(3),J['eR'][1].round(3),'feet',mn(X,FEET))
CK['inverted_row']=lambda X,J,r:('bar-chest gap',gapline(X,TRK,(IX[0],IB),.0145),'start low',round(r[0][0][:,1].min()*100,1),'line',round(ang((J['sL']+J['sR'])/2,J['hip'],(J['aL']+J['aR'])/2)))
CK['push_up']=lambda X,J,r:('low: trunk',mn(r[0][0],TRK),'low elbow',ang(r[0][1]['sR'],r[0][1]['eR'],r[0][1]['wR']),'arm-torso deg',round(ang(r[0][1]['eR'],r[0][1]['sR'],r[0][1]['hR'])))
CK['overhead_press']=lambda X,J,r:('start bar gap',round((np.hypot(r[0][0][TRK|HEAD,1]-1.52,r[0][0][TRK|HEAD,2]-.15).min()-.0145)*100,1))
if __name__=='__main__':run(NE,sys.argv[1:] or list(NE),chk=CK)
