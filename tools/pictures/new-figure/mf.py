"""Morning Flow (1 Jan): loose standing movements, x = his left, z = forward (front view)."""
from nw import *
rad=math.radians;sm3=lambda x:ez(min(1,max(0,x)))
def slp(P,t):
    """through the directions P, t 0..1"""
    n=len(P)-1;i=min(n-1,int(t*n));return SL(P[i],P[i+1],t*n-i)
def foot(q,w,out,rot=0,p=0):
    """foot turning on its ball: rot degrees (+ = to his left), heel up p"""
    d0=nz(v(q*math.sin(rad(out)),0,math.cos(rad(out))));T0=v(q*w,0,0)+d0*.153;a=math.atan2(d0[0],d0[2])+rad(rot);return heel(T0[0],T0[2],p,0,(math.sin(a),0,math.cos(a)))
def body(A,tw,lean,w,out,knee,pl=(0,0),rl=(0,0),hx=0,hz=-.02,look=None):
    """pelvis turned A degrees, chest tw more; pl / rl = heel lift and foot turn for (L,R); knee = angle of the straighter leg"""
    f=v(math.sin(rad(A)),0,math.cos(rad(A)));up=nz(U*math.cos(rad(lean))+f*math.sin(rad(lean)));fw=nz(f-up*(f@up));lf=np.cross(up,fw);F={k:foot(q,w,out,rl[i],pl[i]) for i,(k,q) in enumerate(RL)}
    L=legd(knee);h=v(hx,0,hz);ys=[]
    for k,q in RL:j=h+lf*q*.11;d=F[k][0]-j;ys.append(F[k][0][1]+math.sqrt(max(.01,L*L-d[0]**2-d[2]**2))-lf[1]*q*.11)
    h[1]=min(ys);legs={}
    for k,q in RL:b=F[k];fd=nz(b[1]*[1,0,1]);legs[k]=(tuple(b[0]),tuple(nz(fd+.25*f)),tuple(b[1]),b[2])
    return dict(hip=h,up=up,fwd=fw,legs=legs,arms={k:((q*.3,1,0),(q*.3,-.4,-1),(0,-1,.1),(-q,0,0),.18) for k,q in RL},twist=tw,look=nz(up+v(0,.12,0)) if look is None else look)
def chest(J):l=nz(J['sL']-J['sR']);u=nz((J['sL']+J['sR'])/2-(J['hL']+J['hR'])/2);u=nz(u-l*(u@l));return l,u,np.cross(l,u)
W3=lambda F,x:F[0]*x[0]+F[1]*x[1]+F[2]*x[2]
def arm(a,k,d,deg,pole,hd=None,pn=None,cu=None):
    r=a['arms'][k];a['arms'][k]=(r[0],tuple(pole),tuple(hd if hd is not None else d),tuple(pn if pn is not None else r[3]),r[4] if cu is None else cu);aim(a,k,d,deg);return a
def hand(a,k,c,hd,pn,pole,cu=-.05,al=.085,ou=.022):
    """palm centre at c"""
    hd=nz(v(*hd));pn=nz(v(*pn)-hd*(hd@v(*pn)));a['arms'][k]=(tuple(c-hd*al-pn*ou),tuple(pole),tuple(hd),tuple(pn),cu);return a
# 1
def armsw(t):
    f=2*math.pi*t;s=math.sin(f);sa=math.sin(f-.45);a=body(18*s,8*s,2,.13,6,165);F=chest(Jp(a))
    for k,q in RL:
        x=-q*sa;th=26+60*x if x>0 else 26+58*x;be=14+30*max(0,x);u=W3(F,(q*.14,-math.cos(rad(th)),math.sin(rad(th))));d=W3(F,(-q*.10*max(0,x)+q*.05,-math.cos(rad(th+be)),math.sin(rad(th+be))));r=a['arms'][k];a['arms'][k]=(r[0],r[1],tuple(d),tuple(-F[0]*q),.2);nd.put(a,k,u,d)
    return a
# 2 (side view, x forward), e 0 = sunk, 1 = tall
def wave(e):
    p=13*sm3((e-.55)/.45);Y={};b=heel(.153,0,p);kn=133*(1-e)+172*e;T_=52*(1-e)+90*e;hx=-.20*(1-e)**1.2+.012*e;L=legd(kn);an=b[0];h=v(an[0]*0+hx,an[1]+math.sqrt(L*L-(hx-an[0])**2),0);up=sg(T_)
    a=dict(hip=h,up=up,fwd=fw_(up),legs={k:((an[0],an[1],q*.115),(1,0,q*.05),tuple(b[1]),p) for k,q in LR},arms={k:((.3,1,q*.2),(-.4,-.5,q),D,(0,0,-q),.12) for k,q in LR},look=nz(up*(1-.55*(1-e))+v(0,.5*(1-e),0)))
    th=rad(8+166*ez(e)**1.05)
    for k,q in LR:d=v(math.sin(th),-math.cos(th),q*.10);a['arms'][k]=((0,0,0),(-math.cos(th)*.6,-math.sin(th)*.6-.2,q),tuple(d),(0,0,-q),.12);aim(a,k,d,164)
    return a
# 3
def dead3(t):
    f=2*math.pi*t;s=math.sin(f);s=math.copysign(abs(s)**.85,s);sa=math.sin(f-.42);sa=math.copysign(abs(sa)**.8,sa);l,r_=max(0,s),max(0,-s)
    a=body(43*s,23*s,2,.17,8,166,(34*r_,34*l),(-40*r_,40*l),hx=.035*s,look=(0,1,.04));J=Jp(a);F=chest(J);pf=a['fwd'];pl=np.cross(a['up'],pf)
    for k,q in RL:
        o='R' if k=='L' else 'L';x=-q*sa;sh=J['s'+k];hang=W3(F,(q*.26,-1,.10));m=abs(x)
        if x>0:      # wraps in front, palm on the front of the other shoulder
            c=J['s'+o]+F[2]*.050-F[1]*.035-F[0]*(-q)*.02;hd=nz(F[0]*-q+F[1]*.25-F[2]*.12);w=c-hd*.085+F[2]*.022;P=[hang,W3(F,(q*.25,-.55,.85)),w-sh];pn1=-F[2];pole=nz(F[0]*q*.5-F[1]+F[2]*.45)
        else:        # wraps behind, back of the hand behind the other hip
            c=v(*a['hip'])-pf*.095+pl*(-q)*.055+U*.045;hd=nz(pl*-q-U*.25);w=c-hd*.085-pf*.022;P=[hang,W3(F,(q*.55,-.80,-.42)),w-sh];pn1=-pf;pole=nz(F[0]*q-F[2]*.8)
        L0,L1=straight(166),min(np.linalg.norm(w-sh),straight(172));mid=straight(163);m2=m;b_=sm3((m-.45)/.55);D_=(L0*(1-2*m2)+mid*2*m2) if m2<.5 else (mid*(2-2*m2)+L1*(2*m2-1));d=slp(P,m)
        a['arms'][k]=(tuple(sh+d*D_),tuple(SL(nz(F[0]*q*.25-F[2]),pole,b_)),tuple(SL(d,hd,b_)),tuple(SL(-F[0]*q,pn1,b_)),.12*(1-m)-.04*m)
    return a
# 4
def trunk(t):
    s=math.sin(2*math.pi*t);a=body(12*s,31*s,17,.27,10,150,hz=-.07);
    J=Jp(a);F=chest(J);c=(J['sL']+J['sR'])/2
    for k,q in RL:w=c+F[2]*.255-F[1]*(.030 if k=='L' else -.030)+F[0]*q*.055;a['arms'][k]=(tuple(w),tuple(F[0]*q+F[1]*-.25-F[2]*.1),tuple(-F[0]*q),tuple(-F[1]),.12)
    return a
# 5: t .25 right knee up, .75 left knee up
def march(t):
    t%=1;sd='R' if t<.5 else 'L';h=(t%.5)*2;w=ez(min(1,h/.42)) if h<.42 else 1. if h<.56 else ez(max(0,(1-h)/.44));q=-1 if sd=='R' else 1;K=legd(170);hy=.076+K
    a=body(0,0,0,.11,5,170,hx=-q*.035*w,hz=0);hp=v(*a['hip']);hj=hp+v(q*.11,0,0);th,be=rad(5.4+79*w),rad(5.7+2*w+38*math.sin(math.pi*w)*(1-w*.3))
    kn=hj+TH*v(0,-math.cos(th),math.sin(th));an=kn+SH_*.999*v(0,-math.cos(be),-math.sin(be));a['legs'][sd]=(tuple(an),(q*.05,.2,1),tuple(nz(v(q*.08*(1-w),-.38*math.sin(math.pi*min(1,w*1.0))*.8-.10*w,1))),22*math.sin(math.pi*w)*(h<.42)*0)
    J=Jp(a);J['k'+sd];top=hj+(kn-hj)*.74+U*.078
    for k,g in RL:
        sh=J['s'+k];c=top+v(g*.052,0,.0);hd=nz(v(-g*.10,-.12,1));pn=nz(v(0,-1,-.05));wr=c-hd*.085-pn*.022;d0=nz(v(g,-.03,.10));dl=wr-sh;L=straight(166)*(1-w)+min(np.linalg.norm(dl),straight(170))*w;d=slp([d0,nz(v(g*.62,-.30,.72)),nz(dl)],w)
        a['arms'][k]=(tuple(sh+d*L),tuple(SL((g*.1,-.7,-.7),(g,-.5,-.3),w)),tuple(SL(d0,hd,w)),tuple(SL(v(0,-.25,1),pn,w)),.08*(1-w)-.05*w)
    return a
# 6 (side view, x forward)
def bounce(t):
    n=t*4;i=int(n)%4;x=n%1;up_=math.sin(math.pi*x)**1.3;p=11.5*up_;b=heel(.153,0,p);kn=161+5*up_;h=v(.02,b[0][1]+legd(kn),0);j=[1,-.7,.8,-1][i]*math.sin(2*math.pi*x)
    a=dict(hip=h,up=sg(89),fwd=fw_(sg(89)),legs={k:((b[0][0],b[0][1],q*.115),(1,0,q*.05),tuple(b[1]),p) for k,q in LR},arms={k:((0,1,q*.3),(-1,-.2,q*.4),D,(0,0,-q),.2) for k,q in LR},look=(0,1,0))
    for k,q in LR:d=v(.05+.012*j*q,-1,q*(.27+.035*math.sin(2*math.pi*x-1.1)));a['arms'][k]=((0,0,0),(-1,-.2,q*.4),tuple(d+v(.05,0,0)),(0,0,-q),.2);aim(a,k,d,160+4*math.sin(2*math.pi*x-1.1))
    return a
def both(a,d,deg,gap,lat):
    """both hands along d from the chest, mean elbow angle deg"""
    J=Jp(a);c=(J['sL']+J['sR'])/2;l=nz(lat-d*(lat@d));o=[0.]
    def st(r,it=True):
        if it:
            for _ in range(3):J_=st(r,False);o[0]=float(np.clip(o[0]+.0012*(ang(J_['sL'],J_['eL'],J_['wL'])-ang(J_['sR'],J_['eR'],J_['wR'])),-.18,.18))
        for k,q in RL:p=a['arms'][k];a['arms'][k]=(tuple(c+d*r+l*(q*gap+o[0])),)+tuple(p[1:])
        return Jp(a)
    r=bis(lambda x:(lambda J_:np.mean([ang(J_['s'+k],J_['e'+k],J_['w'+k]) for k in'LR']))(st(x)),.12,.56,deg);st(r);return a
# 7
def golf(t):
    f=2*math.pi*t;s=math.sin(f);s=math.copysign(abs(s)**.9,s);sa=math.sin(f-.30);sa=math.copysign(abs(sa)**.9,sa);l,r_=max(0,s),max(0,-s)
    a=body(48*s,29*s,3,.18,8,165,(38*r_,38*l),(-46*r_,46*l),hx=.04*s,look=(0,1,.04));F=chest(Jp(a));m=abs(sa);g=1 if sa>0 else -1
    d=slp([W3(F,(0,-1,.34)),W3(F,(g*.22,-.25,1)),W3(F,(g*.55,.62,.62))],m)
    for k,q in RL:a['arms'][k]=((0,0,0),tuple(F[0]*q*.8-F[1]*.7),tuple(nz(d+F[1]*.45*m-F[2]*.25*m)),tuple(-F[0]*q),.2)
    return both(a,d,164-60*m**1.5,.07,F[0])
# 8, e 0 = standing, 1 = low
def ballet(e):
    a=body(0,0,1+10*e,.42,35,171*(1-e)+112*e,hz=-.02-.07*e)
    for k,q in RL:
        d=slp([(-q*.40,1,.16+.06*q),(q*.75,.72,.18),(q,-.05,.25),(q*.62,-.75,.40),(-q*.46,-1,.52+.09*q)],e);a['arms'][k]=((0,0,0),(q*.6,-.3,-.8) if e>.35 else (q,-.2,-.3),tuple(d),tuple(SL(SL((0,0,1),(0,-.3,1),e),(-q*.3,0,-1),e)),.06);aim(a,k,d,160)
    return a
def horse(e=1):
    a=body(0,0,4,.44,12,117,hz=-.07);J=Jp(a);F=chest(J);c=(J['sL']+J['sR'])/2-F[1]*.135+F[2]*.215
    for k,q in RL:hand(a,k,c+F[0]*q*.010,U*.98+F[2]*.2,-F[0]*q,F[0]*q-F[1]*.55,-.03)
    return a
# 10: right hand taps up the left arm
NT=7
def tap(t):
    """t 0..NT = taps (whole = contact), NT..NT+1 = the way back"""
    a=body(7,6,2,.12,6,168);J=Jp(a);F=chest(J);sh=J['sL'];nd.put(a,'L',W3(F,(.16,-1,.24)),W3(F,(-.42,-.62,.85)));r=a['arms']['L'];a['arms']['L']=(r[0],r[1],tuple(W3(F,(-.30,-.75,.70))),tuple(-F[1]*.4-F[2]*.5+F[0]*-.6),.18);J=Jp(a);W_1,E,S_=J['wL'],J['eL'],J['sL'];ch=S_-F[0]*.105-F[1]*.075+F[2]*.087
    fa=nz(np.cross(np.cross(nz(E-W_1),W3(F,(.1,.75,.55))),nz(E-W_1)));ua=nz(W3(F,(.35,.05,1)))
    pts=[(W_1+(E-W_1)*.08+fa*.028,fa),(W_1+(E-W_1)*.42+fa*.035,fa),(W_1+(E-W_1)*.80+fa*.043,nz(fa+ua)),(E+(S_-E)*.30+ua*.043,ua),(E+(S_-E)*.64+ua*.047,ua),(S_+ua*.058-F[1]*.01,ua),(ch,nz(F[2]+F[1]*.12))]
    if t<=NT-1:i=min(NT-2,int(t));x=t-i;c=pts[i][0]*(1-x)+pts[i+1][0]*x;n=SL(pts[i][1],pts[i+1][1],x);li=.065*math.sin(math.pi*x)
    else:x=ez(t-(NT-1));c=pts[-1][0]*(1-x)+pts[0][0]*x;n=SL(pts[-1][1],pts[0][1],x);li=.10*math.sin(math.pi*x)
    c=c+n*(.003+li);hd=nz(c-J['sR']);hd=nz(hd-n*(hd@n)+n*.05);return hand(a,'R',c,hd,-n,W3(F,(-1,-.65,.1)),.03),pts
def x_g(t):return 0
# 11 (side view), b 0..1 = belly out
def breath(b):
    up=sg(89.5);h=v(.0,1.0,0);a=dict(hip=h,up=up,fwd=fw_(up),legs={k:((0,.076,q*.115),(1,0,q*.05),(1,0,q*.08)) for k,q in LR},arms={},look=(0,1,0),belly=.026*b)
    a['arms']={k:((.2,1.2,q*.1),(-.3,-1,q),(0,0,-q),(-1,0,0),-.05) for k,q in LR};y=h[1]
    hand(a,'R',v(HB[0]+.026*b,y+.150,.000),(.10,-.02,-1),(-1,0,0),(-.35,-.8,1),.02);hand(a,'L',v(HB[1]+.003*b,y+.372,-.01),(.10,.12,1),(-1,0,-.05),(-.35,-.9,-1),.02);return a
HB=[.134,.142]
def gap(a,k):
    """distance from the palm centre to the nearest skin of the rest of the body, cm"""
    X,J=pose(B,**norm(dict(a)));m=[i for i,b in enumerate(B.bn) if b.endswith('.'+k) and b.startswith(('wrist','metac','finger','lowerarm','upperarm'))];w=ne.W_[:,m].sum(1)<.2;r=a['arms'][k];hd=nz(v(*r[2]));pn=nz(v(*r[3])-hd*(hd@v(*r[3])));p=J['w'+k]+hd*.085+pn*.012
    from scipy.spatial import cKDTree
    return round(cKDTree(X[w]).query(p)[0]*100,1)
Q_=(('obl',''),)
MF=dict(     # F(t), camera, highlights, stills (solid, outline)
 arm_swings=dict(F=armsw,cam=(30,7),hi={('fdelt',''):1,('obl',''):2}),
 body_wave=dict(F=wave,cam=(-20,6),hi={('glute',''):1,('quad',''):1,('delt',''):2,('calf',''):2}),
 dead_arms=dict(F=dead3,cam=(0,8),hi={('obl',''):1,('glute',''):2}),
 trunk_twist=dict(F=trunk,cam=(0,25),hi={('obl',''):1}),
 marches=dict(F=march,cam=(30,7),hi=lambda t:{('hipf','R' if t%1<.5 else 'L'):1,('abs',''):2,('glute','L' if t%1<.5 else 'R'):2}),
 light_bounces=dict(F=bounce,cam=(-28,5),hi={('calf',''):1}),
 golf_swings=dict(F=golf,cam=(0,8),hi={('obl',''):1,('lat',''):1,('glute',''):2}),
 ballet_squat=dict(F=ballet,cam=(0,8),hi={('quad',''):1,('add',''):1,('glute',''):2}),
 horse_stance=dict(F=horse,cam=(18,6),hi={('quad',''):1,('add',''):1,('glute',''):1}),
 body_tapping=dict(F=lambda t:tap(t)[0],cam=(.04,1.34,.05,.54,28,8),hi=lambda t:{k:2 for k in SPOT(t)}),
 slow_breathing=dict(F=breath,cam=(.04,1.36,0,.50,52,6),hi={('abs',''):1}),
)
def SPOT(t):
    i=int(round(t))%NT if t<=NT-1 else 0
    return [[('ext','L'),('flex','L')]]*3+[[('bi','L'),('tri','L')]]*2+[[('delt','L')],[('pec','L')]] and ([('ext','L'),('flex','L')] if i<3 else [('bi','L'),('tri','L')] if i<5 else [('delt','L')] if i==5 else [('pec','L')])
def msheet(p,items,z=300,cols=6):
    W=Image.new('RGB',(cols*z,z*len(items)),(26,29,34))
    for r,(n,ts) in enumerate(items):
        d=MF[n];P=[norm(dict(d['F'](t))) for t in ts];cam=gl.fitall([(a,[],0) for a in P],*d['cam'])
        for i,(t,a) in enumerate(zip(ts,P)):
            h=d['hi'](t) if callable(d['hi']) else d['hi'];draw('Q',lambda s,e,a=a:(a,h),cam,NOA,True);y=rgba('Q').resize((z,z));W.paste(y,(i*z,r*z),y)
    W.save(p)

def cyc(n,N,ms,l1,l2,F=None,ts=None):
    d=MF[n];F=F or d['F'];ts=ts or [i/N for i in range(N)];P=[(norm(dict(F(t))),[]) for t in ts];h=d['hi'];hi=(lambda i:h(ts[i])) if callable(h) else h
    out(n,d['cam'],hi,False,P,[(i,l1(t),l2(t),ms[i] if isinstance(ms,list) else ms) for i,t in enumerate(ts)])
S_=lambda t,lag=0:abs(math.sin(2*math.pi*t-lag))
def g2(n,**k):M_[n]=dict(F=lambda s,e:(MF[n]['F'](e),MF[n]['hi']),mk=0,cam=MF[n]['cam'],hi=MF[n]['hi'],**k);go2(n)
def r_breath():
    k=16;P=[(norm(dict(breath(1.5*ez(i/(k-1))))),[]) for i in range(k)];lv=lambda i:.10+.90*ez(i/(k-1));pl=[(i,lv(i),0,4000/15) for i in range(15)]+[(i,lv(i),0,400) for i in range(15,0,-1)]
    pl=[(i,l,z,round(m)) for i,l,z,m in pl];pl[0]=pl[0][:3]+(pl[0][3]+10000-sum(x[3] for x in pl),);out('slow_breathing',MF['slow_breathing']['cam'],{('abs',''):1},False,P,pl)
def r_tap():
    ts=[i/3 for i in range(19)]+[6+i/6 for i in range(1,6)];cyc('body_tapping',24,125,lambda t:0,lambda t:(.62 if abs(t-round(t))<.01 else .36) if t<=6 else .15,ts=ts)
RUN=dict(arm_swings=lambda:cyc('arm_swings',20,100,lambda t:.30+.28*S_(t,.45),lambda t:.30+.2*S_(t)),
 dead_arms=lambda:cyc('dead_arms',24,104,lambda t:.32+.28*S_(t),lambda t:.3+.2*S_(t)),
 trunk_twist=lambda:cyc('trunk_twist',26,154,lambda t:.32+.28*S_(t),lambda t:0),
 marches=lambda:cyc('marches',28,107,lambda t:.30+.30*S_(t),lambda t:.3+.25*S_(t)),
 light_bounces=lambda:cyc('light_bounces',24,83,lambda t:.28+.32*math.sin(math.pi*((t*4)%1)),lambda t:0),
 golf_swings=lambda:cyc('golf_swings',26,115,lambda t:.32+.28*S_(t),lambda t:.3+.2*S_(t)),
 body_wave=lambda:g2('body_wave',L1=(.45,.60,.42,.35),L2=(.25,.40,.50,.40),ms=(1300,250,1350,100),f=.85,first0=True),
 ballet_squat=lambda:g2('ballet_squat',L1=(.35,.60,.80,.80),L2=(.3,.5,.6,.6),ms=(1450,100,1350,100),f=1.,first0=True),
 body_tapping=r_tap,slow_breathing=r_breath)
ST=dict(arm_swings=(.30,.80,Dw((-.42,.92,.60),(-.36,1.45,.70),10)),body_wave=(1,0,Dw((.52,.85,0),(.52,1.45,0))),dead_arms=(.82,.32,Dw((-.26,-.055,.2),(.26,-.055,.2),0,True)),trunk_twist=(.25,.75,Dw((-.16,.02,.1),(.16,.02,.1),0,True)),marches=(.25,0,Dw((-.42,.55,.45),(-.42,.98,.45))),
 light_bounces=(.125,None,Dw((-.28,.0,.1),(-.28,.24,.1),0,True)),golf_swings=(.30,.80,Dw((-.26,-.055,.2),(.26,-.055,.2),0,True)),ballet_squat=(1,0,Dw((.72,1.05,0),(.72,.62,0))),horse_stance=(1,None,NOA),body_tapping=(3,None,Dw((.46,1.02,.2),(.46,1.42,.1))),slow_breathing=(1.5,None,Dw((.38,1.15,.0),(.62,1.15,.0),0,True)))
def still2(n):
    d=MF[n];t1,t0,ar=ST[n];hold=t0 is None;hi=d['hi'](t1) if callable(d['hi']) else d['hi'];P=[(norm(dict(d['F'](t))),[],0) for t in ((t1,) if hold else (t0,t1))];c=tuple(d['cam']) if len(d['cam'])==6 else gl.fitall(P,*d['cam'],1.13)
    draw(n,lambda s,e:(P[-1][0] if e else P[0][0],hi if e else {}),c,ar,hold);rgba(n).resize((500,500),Image.LANCZOS).save(f'out/st/{n}.png');print('ST',n,flush=True)
if __name__=='__main__':
    for n in sys.argv[2:]:
        try:(still2 if sys.argv[1]=='st' else lambda n:RUN[n]())(n)
        except Exception as x:import traceback;print('FAIL',n,repr(x),traceback.format_exc().splitlines()[-4:],flush=True)
