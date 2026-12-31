"""Twelve spare exercises (31 Dec), poses as f(s,e), e 0..1. x forward in side views, z forward in front views."""
from gm import *
U,D,Z3=v(0,1,0),v(0,-1,0),v(0,0,1)
sg=lambda b:nz(v(math.cos(math.radians(b)),math.sin(math.radians(b)),0))
fw_=lambda up:v(up[1],-up[0],0)
KH=.037+TH*.997
def cache(f):
    C={}
    def g(e):
        k=round(float(e),4)
        if k not in C:C[k]=f(k)
        return dict(C[k])
    return g
quadleg=lambda q,hx:((-SH_+hx,.052,q*.10),(1,-.5,0),(-1,-.20,0))
# 1 thread the needle: right arm goes under the chest to the left
def heel(x,z,p,fl=0,d=(1,0,0)):
    """foot on its ball at (x,z), heel up p degrees: ankle, foot direction, toe bend"""
    c_,s_=math.cos(math.radians(p)),math.sin(math.radians(p));d=nz(v(*d));T0=v(x,fl+.030,z);return T0+d*(-.153*c_+.046*s_)+U*(.153*s_+.046*c_),d*c_-U*s_,p
def slv(f,x0,tg,st=.01):return least_squares(lambda x:[(f(x[0])-tg)],[x0],diff_step=st).x[0]
def bis(f,lo,hi,tg,n=16):
    """f rises from lo to hi"""
    for _ in range(n):
        m=(lo+hi)/2
        if f(m)<tg:lo=m
        else:hi=m
    return (lo+hi)/2
@cache
def needp(e):
    wx=.50;u=ez(min(1,e/.9))
    def mk(c,hx):
        up=sg(c);tw=TWN*46*e
        a=dict(hip=v(0,KH,0),up=up,fwd=fw_(up),legs={k:quadleg(q,0) for k,q in LR},arms={k:((wx,.034,q*.19),(-1,0,q*.35),(1,0,q*.05),D,-.17) for k,q in LR},look=SL((.98,.12,0),(.80,-.42,-.10),e),twist=tw,bend=14*e)
        a['arms']['L']=((wx+.05*e,.034,-.19-.07*e),(-1+.6*e,.5*e,-.35-.7*e),(1,0,-.05),D,-.17)
        sh=Jp(a)['sR'];d=SL(D,(.12,-.55,-.83),e/.45) if e<.45 else SL((.12,-.55,-.83),(.16,0,-1),(e-.45)/.55);tgt=v(0,0,0)
        L=straight(168) if (e<.05 or e>.9) else straight(168-40*math.sin(math.pi*e))
        w=sh+nz(v(*d))*L;w[1]=max(w[1],.040)
        a['arms']['R']=(tuple(w),(-1,.25*e,.35) if e<.9 else (-1,.3,0),tuple(SL((1,0,.05),(.2,.0,-1),e)),tuple(SL(D,(-1,.0,-.1),2*e)) if e<.5 else tuple(SL((-1,.0,-.1),U,2*e-1)),-.05);return a
    yr=lambda J:J['sR'][1]
    y0=yr(Jp(mk(15,0)));tg=.095
    if e==0:x=least_squares(lambda x:[(ang(*[Jp(mk(x[0],0))[i] for i in('sL','eL','wL')])-168)/8],[15],diff_step=.02).x[0];return mk(x,0)
    x=least_squares(lambda x:[(yr(Jp(mk(x[0],0)))-(N0Y()*(1-e)+tg*e))*20],[10-50*e],diff_step=.02).x[0];return mk(x,0)
TWN=1
_n0=[None]
def N0Y():
    if _n0[0] is None:_n0[0]=Jp(needp(0))['sR'][1]
    return _n0[0]
def need(s,e):return needp(e),{('rhom',''):1,('rdelt','R'):1}
# 2 adductor rock-back: left knee down, right leg straight out to the side
@cache
def rockp(e):
    wx=.50;hx=-.23*e;hy=.037+math.sqrt((TH*.997)**2-hx*hx)
    def mk(c):
        up=sg(c);return dict(hip=v(hx,hy,0),up=up,fwd=fw_(up),legs={'L':((-SH_,.052,-.10),(1,-.5,0),(-1,-.20,0)),'R':((0,.076,RZ),(1,.35,0),(1,0,.10))},arms={k:((wx,.034,q*.19),(-1,0,q*.35),(1,0,q*.05),D,-.17) for k,q in LR},look=nz(up+v(.05,.12,0)))
    x=least_squares(lambda x:[(ang(*[Jp(mk(x[0]))[i] for i in('sR','eR','wR')])-170)/8],[15-10*e],diff_step=.02).x[0];return mk(x)
RZ=.930
def rock(s,e):return rockp(e),{('add','R'):1}
# 3 90/90 hip switch, e 0 = knees to his left, 1 = to his right
def swi(s,e):
    ph=math.pi*(1-e);pole=lambda q:v(-math.cos(ph)*-1 if 0 else math.cos(ph),math.sin(ph),0);p=pole(1);xf,zf=.30,.60;arms={};c=-math.cos(ph)
    legs={}
    for k,q in RL:
        an=v(q*xf,.062+.030*math.sin(ph),zf);h=v(q*.11,.10,0);sh_=None;x=nz(an-h);kn=(h+an)/2+nz(p-x*(p@x))*.33;sd=nz(an-kn);t=nz(p-sd*(p@sd));legs[k]=(tuple(an),tuple(p),tuple(nz(t+sd*.35)))
    a=dict(hip=(0,.10,0),up=(0,.955,-.30),fwd=(0,.30,.955),legs=legs,arms={k:((q*.25,.05,-.36),(q*.2,.2,-1),(q*.5,0,-.8),D,-.12) for k,q in RL},look=(0,1,-.06),twist=TWS*14*math.cos(ph));return a,None
TWS=1
BKX=bis(lambda x:-np.linalg.norm(heel(x,-.11,46)[0]-v(-.355,.515,-.11)),-1.4,-.7,-legd(168))
# 4 world's greatest stretch: right foot in front, left hand on the floor, right arm turns up
@cache
def wgsp(e):
    kx=.10;hip=v(kx-.455,.515,0);hx_=.17
    def mk(c):
        up0=sg(c);bk=heel(BKX,-.11,46);a=dict(hip=hip,up=up0,fwd=fw_(up0),legs={'R':((kx,.076,.13),(1,.6,0),(1,0,.05)),'L':(tuple(bk[0]),(.3,-1,0),tuple(bk[1]),bk[2])},arms={},look=nz(up0+v(0,.10,0)),twist=-62*e,bend=8*(1-e))
        a['arms']={'L':((hx_,.034,-.09),(-1,.1,-.6),(1,0,-.1),D,-.17),'R':((.25,.2,.02),(-.3,-.8,.9),(1,-.2,-.2),D,.1)};return a
    c=bis(lambda c:ang(*[Jp(mk(c))[i] for i in('sL','eL','wL')]),-6,50,118+42*e);a=mk(c)
    u0,d0=nz(v(.10,-1,.10)),nz(v(.80,-.16,-.62));u1,d1=nz(v(0,1,.04)),nz(v(0,1,.02));m,md=nz(v(.45,.10,1)),nz(v(.35,.15,1))
    u=SL(u0,m,2*e) if e<.5 else SL(m,u1,2*e-1);d=SL(d0,md,2*e) if e<.5 else SL(md,d1,2*e-1)
    a['arms']['R']=((.2,.3,.3),tuple(u-d*.9),tuple(d),tuple(SL((0,-1,.2),(.5,0,1),e)),-.02 if e>.3 else .1);nd.put(a,'R',u,d);return a
def wgs(s,e):return wgsp(e),{('hipf','L'):1,('rhom',''):1}
# 5 downward dog
def dog(s,e):
    t=math.radians(DG);up=v(math.cos(t),-math.sin(t),0);h=v(0,0,0)
    a=dict(hip=(0,.8,0),up=up,fwd=v(-math.sin(t),-math.cos(t),0),legs={k:((-.6,.112,q*.10),(1,.2,0),(.93,-.36,0)) for k,q in LR},arms={k:((1,.1,q*.2),(0,.3,q),(1,0,q*.06),D,-.17) for k,q in LR},look=nz(up+v(-.12,-.05,0)))
    for k,q in LR:aim(a,k,up+v(0,0,q*.03),174)
    J=Jp(a);dy=.034-J['wR'][1];a['hip']=v(0,.8+dy,0);H=a['hip'][1]
    for k in'LR':r=a['arms'][k];a['arms'][k]=(tuple(v(*r[0])+v(0,dy,0)),)+tuple(r[1:])
    L=legd(165);f0=heel(0,0,14);y=H-f0[0][1];x=math.sqrt(max(.01,L*L-y*y))
    a['legs']={k:((-x,f0[0][1],q*.11),(1,.2,0),tuple(f0[1]),14) for k,q in LR};return a,{('ham',''):1,('calf',''):1}
DG=48
# 6 doorway chest stretch
def door(s,e):
    ln=math.radians(9);up=v(0,math.cos(ln),math.sin(ln));an=v(0,.076,-.30);h=v(0,0,0);H=v(0,.076,-.30)+up*.925;H=v(0,H[1],H[2])
    a=dict(hip=H,up=up,fwd=v(0,-up[2],up[1]),legs={'L':((.10,.076,H[2]+.30),(.05,0,1),(.05,0,1)),'R':(tuple(heel(-.11,-.30,20,0,(0,0,1))[0]),(-.05,0,1),tuple(heel(-.11,-.30,20,0,(0,0,1))[1]),20)},arms={},look=(0,1,.06))
    a['arms']={k:((q*.5,1.6,0),(q,0,0),U,Z3,-.12) for k,q in RL}
    for k,q in RL:nd.put(a,k,v(q*.965,-.05,-.26),v(0,1,0))
    J=Jp(a);z=J['wL'][2]+.045;xx=J['eL'][0]
    for q in(-1,1):s.box(v(q*(xx+.062),1.04,z+.045),v(.055,1.04,.045))
    s.box(v(0,2.12,z+.045),v(xx+.117,.045,.045));return a,{('pec',''):1,('fdelt',''):2}
# 7 chest-supported row
def csr(s,e):
    t=35;up=sg(t);fw=fw_(up);h=v(-.05,.62,0);n=-fw
    a=dict(hip=h,up=up,fwd=fw,legs={k:(lambda b:(tuple(b[0]),(1,.2,0),tuple(b[1]),b[2]))(heel(h[0]-.60,q*.15,28)) for k,q in LR},arms={k:((.4,.4,q*.24),(-.4,0,q),D,(0,0,-q),1) for k,q in LR},look=nz(up+v(.10,.20,0)))
    J=Jp(a);u1=lambda q:nz(-up*.90+n*.36+v(0,0,q*.26))
    for k,q in LR:u=SL((.02,-1,q*.06),u1(q),e);nd.put(a,k,u,v(-.09*e,-1,q*.02*(1-e)))
    J=Jp(a)
    for k in'LR':dumb(s,J['g'+k],(1,0,0),.045,.05)
    c=h+up*.30+fw*.150;s.box(c,v(.31,.032,.135),.025,X=up,Y=fw);b=c+fw*.03
    s.cone(b+up*.15,v(b[0]+.12,.03,0),.022,.022,mat=3);s.cone(b-up*.22,v(b[0]-.10,.03,0),.022,.022,mat=3);s.box(v(b[0]+.02,.02,0),v(.34,.02,.03),mat=3)
    for x in(-.30,.34):s.box(v(b[0]+.02+x,.02,0),v(.03,.02,.20),mat=3)
    return a,{('lat',''):1,('rhom',''):1,('rdelt',''):2,('bi',''):2}
# 9 cossack squat, e = -1..1 (1 = down over his right leg)
CW=.50
def cosp(e):
    k=abs(e);R_=e>=0;q=-1 if R_ else 1;b,o=('R','L') if R_ else ('L','R');t=math.radians(CS[3]*k);up=v(0,math.cos(t),math.sin(t));fw=v(0,-up[2],up[1]);an=v(q*CW,.076,0);fo=v(-q*CW,.076,0);Ls=legd(173);hz=-.02*(1-k)+CS[1]*k
    # the long leg stays straight; the depth gives the knee angle of the other one
    def hip(x,hz=hz):hj=v(x*q-q*.11,0,hz);d=hj-fo;return v(x*q,.076+math.sqrt(max(.01,Ls*Ls-d[0]**2-hz*hz)),hz)
    if not _x1:_x1.append(slv(lambda x:np.linalg.norm(hip(x,CS[1])+v(q*.11,0,0)-an)*10,.33,legd(CS[2])*10))
    h=hip(_x1[0]*k)
    legs={b:(tuple(an),(q*.32,.1,1),(q*.32,0,1)),o:(tuple(fo),(-q*.32*(1-k)-q*.10*k,.6*k,1),tuple(nz(v(-q*.32,.95*cl((k-.35)/.65),1))))}
    a=dict(hip=h,up=up,fwd=fw,legs=legs,arms={j:((g*.1,1.3,.5),(g*.4,-1,0),tuple(Z3),(-g,0,0),.05) for j,g in RL},look=nz(v(0,1,.22*k)))
    for j,g in RL:aim(a,j,SL((g*.05,-.45,.9),(-g*.06,.02,1),k),172)
    return a
_x1=[]
CS=[.36,-.20,90,33]
def cos_(s,e):return cosp(e),{('quad','R'):1,('glute','R'):1,('add','L'):2}
# 10 lateral step-down: right leg on a low step
STH=.125
LS=[124,20,.15]
def _low(kd):
    L=legd(kd);hz=-.02-LS[2];hy=STH+.076+math.sqrt(L*L-hz*hz);l=legd(172);dx,dz=.155-.10,-.10-hz;return hy-math.sqrt(l*l-dx*dx-dz*dz)
_kd=[]
@cache
def lsdp(e):
    fx=-.12;fz=-.10
    def mk(kd,hz):
        L=legd(kd);h=v(-.01,STH+.076+math.sqrt(L*L-hz*hz),hz);t=math.radians(LS[1]*e);up=v(0,math.cos(t),math.sin(t));hl=h+v(.11,0,0);l=legd(172);f=v(.155,0,-.02+(fz+.02)*e);dx,dz=f[0]-hl[0],f[2]-hl[2]
        return dict(hip=h,up=up,fwd=v(0,-up[2],up[1]),legs={'R':((fx,STH+.076,0),(-.05,0,1),(-.05,0,1)),'L':((f[0],h[1]-math.sqrt(l*l-dx*dx-dz*dz),f[2]),(.03,0,1),(.05,.30,1))},arms={k:((q*.1,1.2,.5),(q*.6,-1,-.2),tuple(Z3),(-q,0,0),.1) for k,q in RL},look=(0,1,.05))
    if not _kd:_kd.append(slv(lambda x:_low(x)*100,LS[0],7.9,.02));print('step-down knee',round(_kd[0]))
    a=mk(172*(1-e)+_kd[0]*e,-.02-LS[2]*e)
    for k,q in RL:aim(a,k,SL((q*.35,-1,.05),(q*.10,-.12,1),e),165)
    return a
def lsd(s,e):
    s.box(v(-.12,STH-.03,.05),v(.15,.03,.22),.02)
    for x in(-.24,.0):s.box(v(x,(STH-.06)/2,.05),v(.02,(STH-.06)/2,.19),mat=3)
    return lsdp(e),{('quad','R'):1,('gmed','R'):1,('glute','R'):2}
# 11 woodchop, high pulley at his left, pull down to the right hip
def chopp(e):
    az=math.radians(26-58*e);fx=.27;t=math.radians(4+9*e);y=.076+math.sqrt(legd(168-12*e)**2-(fx-.11)**2)
    fw0=v(math.sin(az),0,math.cos(az));up=nz(U*math.cos(t)+fw0*math.sin(t));fw=nz(fw0-up*(fw0@up));h=v(.03-.09*e,y,0)
    hl=cl((e-.35)/.65)
    a=dict(hip=h,up=up,fwd=fw,legs={'R':((-fx,.076,0),(-.25,0,1),(-.25,0,1)),'L':(lambda b:(tuple(b[0]),tuple(SL((.25,0,1),(-.45,0,1),e)),tuple(b[1]),b[2]))(heel(fx+.036*(1-hl)-.02*hl,.149,42*hl,0,SL((.25,0,1),(-.50,0,1),hl)))},arms={},look=nz(v(0,1,.05)),twist=TWC*(30-44*e))
    d=SL((.60,.66,.42),(-.02,.02,1),e/.5) if e<.5 else SL((-.02,.02,1),(-.50,-.72,.48),(e-.5)/.5);a['arms']={k:((.0,1.3,.5),(q*.5,-1,0),tuple(d),(-q,0,0),1) for k,q in RL}
    J=Jp(a);c=(J['sL']+J['sR'])/2
    dl=[0.]
    def st(r,it=True):
        if it:
            for _ in range(3):J_=st(r,False);dl[0]=float(np.clip(dl[0]+.0012*(ang(J_['sL'],J_['eL'],J_['wL'])-ang(J_['sR'],J_['eR'],J_['wR'])),-.16,.16))
        for k,q in RL:
            sd=nz(np.cross(U,d)) if abs(d[1])<.98 else v(1,0,0);w=c+d*r+sd*(q*.028+dl[0]);p=a['arms'][k];a['arms'][k]=(tuple(w),(q*.6,-1,-.1),tuple(d),tuple(-sd*q),1)
        return Jp(a)
    r=bis(lambda x:(lambda J_:np.mean([ang(J_['s'+k],J_['e'+k],J_['w'+k]) for k in'LR']))(st(x)),.12,.56,159);dl[0]+=0;st(r);return a
TWC=1
def chop(s,e):
    a=chopp(e);J=Jp(a);g=(J['gL']+J['gR'])/2;pu=v(1.02,2.02,.02);dr=nz(pu-g);s.cone(g-dr*.03,g+dr*.05,.016,.016,mat=3);s.cone(g+dr*.05,pu,.006,.006,mat=3);cyl(s,pu+v(.02,0,0),(0,0,1),.02,.05);s.box(v(1.10,1.08,.02),v(.035,1.08,.035));s.box(v(1.10,.02,.02),v(.12,.02,.24));return a,{('obl',''):1,('lat',''):2}
# 12 single-leg calf raise on a step
SC=.16
def calfr(s,e):
    b=heel(.09,.09,-13+50*e,SC);an=b[0]
    h=v(an[0]+.035,an[1]+legd(174),0);up=sg(89)
    a=dict(hip=h,up=up,fwd=fw_(up),legs={'R':(tuple(an),(1,0,0),tuple(b[1]),b[2]),'L':((h[0]-.30,h[1]-.78,-.10),(1,0,0),(.55,-.83,0))},arms={'R':((0,1,.3),(-.3,-1,.2),D,(0,0,-1),.2),'L':((0,1,-.3),(-.4,-1,-.4),(1,.1,0),(0,0,1),1)},look=(0,1,0))
    g=v(.36,1.30,-.26);a['arms']['L']=(grip(g,(.95,.30,0),(0,0,1)),(-.3,-1,-.5),(.95,.30,0),(0,0,1),1);aim(a,'R',v(.05,-1,.16),168)
    s.box(v(.13,SC-.03,.02),v(.155,.03,.30),.015)
    for z in(-.22,.26):s.box(v(.13,(SC-.06)/2,z),v(.12,(SC-.06)/2,.02),mat=3)
    s.box(v(.42,1.0,-.29),v(.03,1.0,.03));s.box(v(.42,.02,-.29),v(.12,.02,.10));return a,{('calf','R'):1}
Fm=lambda f:dict(F=f,mk=0)
def reg(n,fn_,cam,**k):M_[n]=dict(F=fn_,mk=0,cam=cam,hi=fn_(S(),1)[1] if 'hi' not in k else k.pop('hi'),**k)
def dumbreg():
    reg('thread_needle',need,(84,44),ms=(2000,2000,2000,500),**STR)
    reg('adductor_rock_back',rock,(142,7),ms=(2000,2000,1500,500),**STR)
    reg('hip_switch_90_90',swi,(180,24),hi=lambda t:{('glute','R' if t<=.5 else 'L'):1,('gmed','R' if t<=.5 else 'L'):1},ms=(1300,1500,1300,1500),L1=(1,.45,1,1),f=1.)
    reg('worlds_greatest_stretch',wgs,(152,10),ms=(1800,2000,1500,500),**STR)
    reg('downward_dog',dog,(-16,6));reg('doorway_chest_stretch',door,(28,7))
    reg('chest_supported_row',csr,(-50,38),L1=HARDTOP,L2=(.30,.70,1,.90))
    reg('cossack_squat',cos_,(-14,8));reg('lateral_step_down',lsd,(-14,7),L1=(.45,.8,1,1),L2=(.4,.7,.9,.9),ms=(3000,300,1000,500),f=1.)
    reg('cable_woodchop',chop,(0,8),L1=(.75,1,1,.95),L2=(.7,.8,.6,.5));reg('sl_calf_raise',calfr,(.05,.70,0,.76,-62,5),L1=(.70,.95,1,1),ms=(1000,1000,3000,300))
def suitp(p,arm=True):
    b=ne.farp()[0];a=dict(b);sp=.80
    def foot(p,z):
        p%=1
        if p<.55:u=ez(np.clip((p-.32)/.23,0,1));return ((.21-sp*p,.076+.090*u,z),(1,0,0),(1-.2*u,-.6*u,0),36*u)
        u=(p-.55)/.45;e=ez(u);x0=.21-sp*.55;w=ez(min(1,u/.6));return ((x0+(.21-x0)*e,.166*(1-e)+.076*e+.05*math.sin(math.pi*u),z),(1,.05,0),(.8+.2*w,-.6*(1-w)+.2*math.sin(math.pi*u)*w,0),36*(1-w))
    a['hip']=v(0,.974+.008*math.cos(4*math.pi*(p-.27)),0);a['legs']={'R':foot(p,.09),'L':foot(p+.5,-.09)};a['arms']={};cs=ne.hang(a,.285,172);sw=.22*math.sin(2*math.pi*(p+.05))
    a['arms']['L']=((0,1,-.3),(-.5,-.6,-.5),(sw*.8,-1,0),(0,0,1),.18);aim(a,'L',v(sw,-1,-.13),164);return a,cs
def suit(s,e,p=.27):
    a,cs=suitp(p);dumb(s,cs['R'],(1,0,0),.055,.062) if 0 else bells(s,{'R':cs['R']},(1,0,0),.055,.062);return a,{('obl','L'):1,('flex','R'):2,('ext','R'):2}
def x_suit():
    P=[];sp=.80
    for i in range(20):
        s=S();a,hi=suit(s,1,i/20+.02)
        for j in range(-4,5):
            x=j*.40-(sp*i/20)%.40+.1
            if -.72<x<.72:s.box(v(x,.003,0),v(.012,.003,.30))
        P.append((norm(dict(a)),s.p[:]))
    out('suitcase_carry',(112,7),hi,False,P,[(i,1,.75,58) for i in range(20)])
M_['suitcase_carry']=dict(run=x_suit,F=suit,mk=0,cam=(112,7),hi={('obl','L'):1,('flex','R'):2,('ext','R'):2})
dumbreg()
def x_cos():
    k=12;P=[];E_=[ez(i/(k-1)) for i in range(k)]
    for g in(1,-1):
        for e in E_:P.append((norm(dict(cosp(g*e))),[]))
    def hi(i):b,o=('R','L') if i<k else ('L','R');return {('quad',b):1,('glute',b):1,('add',o):2}
    pl=[]
    for b in(0,k):
        lv=lambda i,f:(f*PCH((.40,.85,1),E_[i]),f*PCH((.30,.65,1),E_[i]))
        pl+=[(b,.30,.2,350)]+[(b+i,*lv(i,.72),180) for i in range(1,k-1)]+[(b+k-1,1,1,450)]+[(b+i,*lv(i,1),105) for i in range(k-2,0,-1)]
    out('cossack_squat',(-14,8),hi,False,P,pl)
M_['cossack_squat']['run']=x_cos
for n_ in M_:
    if M_[n_].get('F') in(need,rock,swi,wgs,csr,lsd,chop,calfr):M_[n_]['first0']=True
import gl
_ft=gl.fitall;gl.fitall=lambda o,y,p,mar=1.09:_ft(o,y,p,mar)
ARW=dict(thread_needle=Dw((.76,0,.24),(.76,0,-.16)),adductor_rock_back=Dw((.22,.88,0),(-.16,.88,0),0,True),hip_switch_90_90=Dw((-.24,0,-.62),(.24,0,-.62),0,True),worlds_greatest_stretch=Dw((.52,.72,.2),(.30,1.15,.2),-10),
 chest_supported_row=Dw((.42,.16,.66),(.08,.36,.66)),suitcase_carry=Dw((-.25,0,-.40),(.38,0,-.40)),cossack_squat=Dw((-.60,1.12,0),(-.76,.72,0)),lateral_step_down=Dw((.44,.62,0),(.44,.20,0)),cable_woodchop=Dw((.66,1.50,.3),(.44,.98,.3)),sl_calf_raise=Dw((-.05,.24,.40),(-.05,.50,.40)))
def still(n):
    d=M_[n];f=d['F'];hold=n in('downward_dog','doorway_chest_stretch','suitcase_carry');P=[]
    for e in((1,) if hold else(0,1)):s=S();a,_=f(s,e);P.append((norm(dict(a)),s.p[:],0))
    c=d['cam'];cam=tuple(c) if len(c)==6 else gl.fitall(P,*c);cam=(cam[0]+.10*0,cam[1]-.07,cam[2],cam[3]*1.08,*cam[4:]) if n=='thread_needle' else cam;hi=d['hi'](1) if callable(d['hi']) else d['hi']
    draw(n,lambda s,e:(f(s,e)[0],hi if e else {}),cam,ARW.get(n,NOA),hold);os.makedirs('out/st',exist_ok=True);rgba(n).resize((500,500),Image.LANCZOS).save(f'out/st/{n}.png');print('ST',n,flush=True)
if __name__=='__main__':
    A=sys.argv[1:]
    if A[0]=='check':check(A[1:])
    elif A[0]=='sheet':sheet(A[2:],A[1])
    elif A[0]=='st':[still(n) for n in A[1:]]
    elif A[0]=='scan':
        for n in A[1:]:
            d=M_[n];r={}
            for e in(0,1):
                s=S();a,_=d['F'](s,e);X,J=pose(B,**norm(dict(a)));s.p=[q for q in s.p if q[1]>1.5];hi=d['hi'](e) if callable(d['hi']) else d['hi'];hi={k:x for k,x in hi.items() if x==1}
                for p in(5,20,35,50):
                    for y in range(-180,180,20):r.setdefault((y,p),[]).append(look(n,(s,X,J,hi),(*(v(*a['hip'])*[1,0,1]+v(0,.6,0)),1.3,y,p))[0])
            o=sorted(r.items(),key=lambda x:-min(x[1])-.3*sum(x[1]));print(n,'now',d['cam'],[(k,x) for k,x in o[:12]],flush=True)
    elif A[0]=='go':
        for n in A[1:]:
            try:go2(n)
            except Exception as x:import traceback;print('FAIL',n,repr(x),traceback.format_exc().splitlines()[-4:],flush=True)
