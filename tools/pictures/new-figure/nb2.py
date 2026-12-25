from nb import *
from batch2 import cyl,ST
from batch3 import tubez
import studio
@lru_cache(None)
def bpp(e):
    a=dict(hip=(0,.530,0),up=(-1,0,0),fwd=(0,1,0),legs={k:((.43,.076,q*.235),(1,1,q*.1),(1,0,q*.25)) for k,q in LR},arms={k:((0,0,0),(.45,-1,q*.75),(-.05,1,0),(1,.05,0),1) for k,q in LR})
    if e:c=lambda q:v(-.365,.690,q*.39);[a['arms'].__setitem__(k,(grip(c(q),(-.05,1,0),(1,.05,0)),)+a['arms'][k][1:]) for k,q in LR];return a,v(-.365,.690,0)
    for k,q in LR:g=togrip(a,k,lambda y,q=q:(-.475,y,q*.39),1.2,170)
    return a,v(g[0],g[1],0)
def bpress(s,e):
    a,c=bpp(e);s.cone(c-v(0,0,.88),c+v(0,0,.88),.014,.014,mat=3)
    for q in(-1,1):cyl(s,c+v(0,0,q*.72),(0,0,1),.022,.17)
    benchx(s,-.88,.20,BT);return a,({('pec',''):1,('tri','R'):2} if e else {})
def abd(s,e):
    t=math.radians(33);hy=1.004;an=(.11+.9285*math.sin(t),hy-.9285*math.cos(t),.05) if e else (.085,.095,.10);x=-.72
    a=dict(hip=(0,hy,0),up=v(-.03 if e else 0,1,0),fwd=Z3,legs={'R':((-.095,.076,0),(0,0,1),(0,0,1)),'L':(an,(0,0,1),(.2*math.sin(t) if e else 0,-.1,1))},arms={'R':(grip((x+.0,1.30,.12),(-1,.15,.1),(0,0,1)),(-.3,-1,-.2),(-1,.15,.1),(0,0,1),1),'L':((.205,1.150,-.01),(1,-.2,-.5),(-.15,-.72,.66),(-1,0,-.1),.10)})
    J=Jp(a);s.box(v(x,1.06,.12),v(.022,1.06,.022));s.box(v(x,.02,.12),v(.16,.025,.22));cyl(s,(x+.06,.13,.12),(0,0,1),.02,.05)
    p=J['aL']+(J['kL']-J['aL'])*.13;cyl(s,p,nz(J['kL']-J['aL']),.03,.050,3);s.cone(v(x+.09,.10,.12),p,.007,.007,mat=3);return a,({('gmed','L'):1,('gmed','R'):2} if e else {})
@lru_cache(None)
def curlp(e,rev):
    t=math.radians(30 if e else -50);hd=v(math.cos(t),math.sin(t),0);pn=v(math.sin(t),-math.cos(t),0)*(1 if rev else -1);wr=v(.665,.468,.07)
    def mk(hx,hy,ax,l):return dict(hip=(hx,hy,0),up=(math.sin(l),math.cos(l),0),fwd=(math.cos(l),-math.sin(l),0),legs={k:((ax,.075,q*.12),(1,-.5,0),(-.75,-.65,0)) for k,q in LR},arms={'R':(tuple(wr),(-.2,-1,.25),tuple(hd),tuple(pn),1),'L':((.45,.464,-.155),(-.3,-1,-.5),(1,0,.02),D,-.17)},look=v(.45,.9,0))
    x=res(mk,lambda J,hx,hy,ax,l:[(J['eR'][1]-.474)*20,(J['kR'][1]-.042)*20,(ang(J['hR'],J['kR'],J['aR'])-62)/6,(ang(J['sR'],J['eR'],J['wR'])-112)/8,(l-.92)*1.5],[.0,.45,-.22,.92],.02);print('lean',x.round(2));return dict(mk(*x),soft=[(B.J['l-elbow']+v(0,0,.025),.045,25)]),wr+hd*GO[0]+pn*GO[1]
def curlb(s):s.box(v(.39,.395,0),v(.245,.035,.17),.022);s.box(v(.52,.18,0),v(.025,.18,.025),mat=3);s.box(v(.52,.02,0),v(.025,.02,.18),mat=3)
def wcurl(s,e):
    a,c=curlp(e,0);m=lambda p:(p[0],p[1],-p[2]);f=lambda r:(m(r[0]),m(r[1]),m(r[2]),m(r[3]),r[4]);a=dict(a);a['arms']={'L':f(a['arms']['R']),'R':f(a['arms']['L'])};a['soft']=[(B.J['r-elbow']+v(0,0,.025),.045,25)];c=v(*m(c));dumb(s,c,(0,0,1),.05,.04);curlb(s);return a,({('flex','L'):1} if e else {})
def rwcurl(s,e):a,c=curlp(e,1);dumb(s,c,(0,0,1),.045,.03);curlb(s);return a,({('ext','R'):1} if e else {})
@lru_cache(None)
def bikep():
    a=dict(hip=(-.05,1.137,0),up=nz(v(.32,.947,0)),fwd=v(.947,-.32,0),legs={'R':((.005,.235,.11),(1,0,0),(1,-.12,0)),'L':((.005,.565,-.11),(1,.3,0),(1,-.05,0))},arms={k:((0,0,0),(-.2,-1,q*.35),(1,-.12,0),(-.12,-1,0),.80) for k,q in LR},look=v(.12,.99,0))
    for k,q in LR:aim(a,k,v(1,-.40,q*.0),152)
    return a
def bike(s,e):
    a=bikep();J=Jp(a);c=v(.12,.30,0);g=(J['gL']+J['gR'])/2;s.cone(g-v(0,0,.27),g+v(0,0,.27),.016,.016,mat=3)
    tubez(s,(.52,.40,0),(g[0]-.02,g[1],0));tubez(s,(.10,.30,0),(-.055,1.0,0));tubez(s,(.10,.30,0),(.70,.36,0));cyl(s,(.66,.36,0),(0,0,1),.05,.21);s.ell(v(-.045,1.018,0),(.15,.038,.10),v(1,0,0),v(0,1,0),k=0,mat=3)
    tubez(s,(-.42,.045,0),(.92,.045,0));tubez(s,(.10,.30,0),(.10,.05,0))
    for x in(-.42,.92):tubez(s,(x,.035,-.26),(x,.035,.26),.03,3)
    for q,py in((1,.13),(-1,.47)):s.cone(c+v(0,0,q*.065),v(.12,py,q*.065),.014,.014,mat=3);s.box(v(.125,py+.012,q*.12),v(.05,.012,.05),.008,mat=3)
    return a,{('quad',''):1,('glute',''):2}
PK=.030
def pack(s,e):
    an=math.radians(5);ys=lambda x:.12+math.tan(an)*x;h=v(0,ys(0)+.982,0);up=nz(v(.07,1,0));fw=nz(v(1,-.07,0));g=lambda x,y,z:h+up*y+fw*z+v(0,0,x)
    s.box(g(0,.255,-.222+PK),v(.105,.235,.155),.05,X=fw,Y=up);s.box(g(0,.16,-.34+PK),v(.028,.12,.11),.025,X=fw,Y=up,mat=3);s.ell(g(0,.105,.008),(.176,.036,.128),v(0,0,1),up,k=0,mat=3)
    a=packp(h,up,fw,ys);Xp=pose(B,**a)[0];Np=normals(Xp,B.Q);on=lambda p:(lambda k:Xp[k]+Np[k]*.003)(np.argmin(np.where(TRK,((Xp-p)**2).sum(1),9)))
    for q in(-1,1):
        P_=[g(q*.09,y,z) for y,z in((.47,-.13),(.53,-.09),(.56,-.04),(.57,0),(.55,.05),(.51,.09),(.45,.11),(.38,.11))]+[g(q*x,y,z) for x,y,z in((.12,.31,.10),(.15,.25,.05),(.16,.20,-.02),(.14,.16,-.09))]
        P_=[on(p) for p in P_]
        for x,y in zip(P_,P_[1:]):s.cone(x,y,.014,.014,mat=3)
    X=v(math.cos(an),math.sin(an),0);Y=v(-math.sin(an),math.cos(an),0);s.box(v(.05,ys(.05)-.045,0),v(.80,.045,.30),.02,X=X,Y=Y)
    for q in(-1,1):s.cone(v(.80,.12,q*.33),v(.90,1.28,q*.33),.022,.022,mat=3);s.cone(v(.89,1.16,q*.33),v(.54,1.13,q*.33),.02,.02,mat=3)
    s.box(v(.91,1.33,0),v(.03,.12,.33),.02);s.box(v(.72,.03,0),v(.05,.03,.28),mat=3)
    return a,{('glute',''):1}
def packp(h,up,fw,ys):
    return dict(hip=h,up=up,fwd=fw,legs={'L':((.29,ys(.29)+.079,-.09),(1,0,0),(1,.10,0)),'R':((-.36,ys(-.36)+.180,.09),(1,0,0),(.80,-.60,0))},arms={'L':((-.19,ys(0)+1.03,-.27),(-1,-.3,-.2),(.1,-1,0),(0,0,1),.25),'R':((.24,ys(0)+1.05,.27),(-1,-.5,.2),(.5,-.7,0),(0,0,-1),.25)})
def prone(s,e):
    hy=.614;t=math.radians(83 if e else 16);kn=v(TH,hy,0);an=kn+SH_*v(math.cos(t),math.sin(t),0)
    a=dict(hip=(0,hy,0),up=(-1,0,0),fwd=(0,-1,0),legs={'L':((an[0],an[1],.10),(.3,-1,0),(math.sin(t)*1.,-math.cos(t),0) if e else (.5,-.9,0)),'R':((TH+SH_*.998,hy-.012,-.10),(0,-1,0),(.45,-.9,0))},arms={k:((-.80,.47,q*.215),(-.1,-.3,q),(-.3,-1,0),(0,0,-q),.55) for k,q in RL},look=v(-1,.42,0))
    J=Jp(a);s.box(v(-.25,.435,0),v(.62,.04,.145),.025)
    for x in(-.72,.22):s.box(v(x,.20,0),v(.03,.20,.03),mat=3);s.box(v(x,.02,0),v(.03,.02,.22),mat=3)
    p=J['aL']+(J['kL']-J['aL'])*.10;cyl(s,p,nz(J['kL']-J['aL']),.03,.05,3);s.cone(v(1.30,.14,.10),p,.007,.007,mat=3);cyl(s,(1.33,.13,.10),(0,0,1),.02,.05);s.box(v(1.41,.75,0),v(.035,.75,.035));s.box(v(1.41,.02,0),v(.14,.02,.24));return a,({('ham','L'):1} if e else {})
HB=2.50
@lru_cache(None)
def hangp():
    pn=(0,0,1)
    def mk(hy):return dict(hip=(0,hy,-.03),up=(0,1,-.01),fwd=Z3,legs={k:((q*.075,hy-.915,-.10),(0,0,1),(0,-.8,.6)) for k,q in RL},arms={k:(grip((q*.215,HB,0),U,pn),(q,-.1,-.4),U,pn,1) for k,q in RL})
    return mk(res(mk,lambda J,hy:[(ang(J['sR'],J['eR'],J['wR'])-172)/8+20*np.linalg.norm(J['gL']-v(.215,HB,0))],[1.25],.01)[0])
def hang(s,e):
    s.cone(v(-.62,HB,0),v(.62,HB,0),.0145,.0145,mat=3)
    for q in(-1,1):s.box(v(q*.64,HB/2+.01,0),v(.03,HB/2+.01,.03));s.box(v(q*.64,.02,0),v(.04,.02,.25))
    return hangp(),{('flex',''):1,('ext',''):1}
WX=.305
@lru_cache(None)
def ankp(e):
    def mk(hx,hy):return dict(hip=v(hx,hy,0),up=v(.06,.998,0),fwd=v(.998,-.06,0),legs={'R':((0,.076,.10),(1,0,0),(1,0,0)),'L':((-.70,.145,-.10),(1,-.3,0),(.84,-.54,0))},arms={k:((WX-.042,1.10,q*.24),(-.5,-.8,q*.7),U,(1,0,0),-.17) for k,q in LR},look=v(.05,1,0))
    x=res(mk,lambda J,hx,hy:[(J['kR'][0]-(ANK[0] if e else .035))*20,(ang(J['hR'],J['kR'],J['aR'])-(122 if e else 150))/20],[-.12 if e else -.30,.80 if e else .90],.01);return mk(*x)
ANK=[.262]
def ank(s,e):s.box(v(WX+.035,.88,-.10),v(.035,.88,.42));return ankp(e),({('calf','R'):1} if e else {})
@lru_cache(None)
def neckp():
    a=dict(hip=v(0,.5,0),up=U,fwd=(1,0,0),legs={k:((.47,.076,q*.12),(1,1,0),(1,0,0)) for k,q in LR},arms={'R':((.3,1.0,.1),(1,-.9,.45),(0,1,0),(-1,0,0),.1),'L':((.33,.625,-.15),(-1,-.3,-.4),(1,-.1,0),D,.05)},look=v(-.03,1,0))
    X=pose(B,**a)[0];f=lambda y:X[HEAD&(abs(X[:,1]-y)<.006)&(abs(X[:,2])<.03),0].max();y0=1.20;y1=1.31;p0=v(f(y0),y0,0);p1=v(f(y1),y1,0);hd=nz(p1-p0);pn=v(-hd[1],hd[0],0);print('forehead',p0.round(3),p1.round(3));w=p0-hd*.055-pn*NK[0]
    a['arms']['R']=((w[0],w[1],.012),(1,-.9,.45),tuple(hd),tuple(pn),NK[1]);return a
def neck(s,e):return neckp(),{('neck',''):1}
NK=[.026,.02]
def ank(s,e):s.box(v(WX+.035,.88,-.10),v(.035,.88,.42));return ankp(e),({('calf','R'):1} if e else {})
@lru_cache(None)
def brp(e):
    d=nz(v(-.62,0,.78) if e else v(.72,0,.70));pn=nz(v(.78,0,.62) if e else v(.70,0,-.72));h=v(0,1.006,0)
    a=dict(hip=h,up=U,fwd=Z3,legs={k:((q*.115,.076,0),(0,0,1),(q*.1,0,1)) for k,q in RL},arms={'R':((-.3,1.2,.3),(-.0,-1,-.02),tuple(d),tuple(pn),1),'L':((.27,.94,.035),(.35,0,-1),(-.02,-1,.1),(-1,0,-.35),.2)})
    for _ in range(4):J=Jp(a);el=J['sR']+v(-.045,-.271,.02);w=el+d*LA[1];a['arms']['R']=(tuple(w),)+a['arms']['R'][1:]
    return a
def bandrot(s,e):
    a=brp(e);J=Jp(a);p=J['gR'];b=v(.85,J['eR'][1],.18);X=nz(b-p);s.box((p+b)/2,v(np.linalg.norm(b-p)/2,.022,.0035),.003,X=X,Y=nz(v(0,1,0)-X*X[1]),mat=3)
    if e:s.box(v(.89,1.0,.18),v(.035,1.0,.035))
    return a,({('infra','R'):1} if e else {})
@lru_cache(None)
def frp(e):
    pn=v(0,1,0) if e else v(1,0,0)
    a=dict(hip=v(0,1.006,0),up=U,fwd=Z3,legs={k:((q*.115,.076,0),(0,0,1),(q*.1,0,1)) for k,q in RL},arms={'R':((-.24,1.2,.28),(0,-1,0),(0,0,1),tuple(pn),1),'L':((.27,.94,.035),(.35,0,-1),(-.02,-1,.1),(-1,0,-.35),.2)})
    for _ in range(4):J=Jp(a);w=J['sR']+v(-.035,-.272,.02)+v(0,0,LA[1]);a['arms']['R']=(tuple(w),)+a['arms']['R'][1:]
    return a
def frot(s,e):
    a=frp(e);c=Jp(a)['gR'];ax=v(-1,0,0) if e else v(0,1,0);s.cone(c-ax*.05,c+ax*.17,.0135,.0135,mat=3);cyl(s,c+ax*.165,ax,.035,.045);cyl(s,c-ax*.062,ax,.012,.028);return a,({('flex','R'):1,('ext','R'):1,('bi','R'):2} if e else {})
def fing(s,e):
    x6=((-20,-6,8,22),(-.30,-.32,-.32,-.30),((.052,.004,-.062),(.074,.006,-.098),(.092,.008,-.128))) if e else ((3,1,-2,-6),(.42,.42,.44,.48),((.066,.040,-.040),(.106,.058,-.022),(.138,.064,-.004)))
    a=dict(hip=v(0,0,0),up=U,fwd=Z3,legs={k:((q*.115,-.93,0),(0,0,1),(0,0,1)) for k,q in RL},arms={'R':((-.52,.86,.10),(-.6,-1,-.5),(0,1,0),(0,0,1),0,x6),'L':((.27,-.07,.035),(.35,0,-1),(-.02,-1,.1),(-1,0,-.35),.2)})
    T_=Jp(a)['tipsR'];T_=[t-v(0,.012,0) for t in T_];m=sum(T_)/5
    for i in range(5):
        p,q_=T_[i],T_[(i+1)%5];out=lambda t:t+nz(t-m)*.009
        s.cone(out(p),out(q_),.0035,.0035,mat=3)
    return a,({('ext','R'):1} if e else {})
studio.FRONT|={'prone_leg_curl','wrist_curl','reverse_wrist_curl','finger_extension'};studio.FRONTB|={'band_ext_rotation'}
NB=dict(bench_press=(bpress,(-.15,.62,0,1.02,-38,20),Dw((-1.24,1.06,0),(-1.24,.70,0),0,True),0),cable_hip_abduction=(abd,(-.02,1.03,0,1.16,146,6),Dw((.24,-.04,.1),(.78,.12,.1),-16),0),
 wrist_curl=(wcurl,(.46,.54,0,.48,22,36),Dw((.92,.38,.07),(.90,.62,.07),18),0),reverse_wrist_curl=(rwcurl,(.46,.54,0,.48,28,24),Dw((.92,.38,.07),(.90,.62,.07),18),0),
 cardio_z2=(bike,(.22,1.0,0,1.08,-12,5),Dw((.25,.55,.2),(.34,.10,.2),-14),1),backpack_walk=(pack,(.12,1.02,0,1.10,-14,6),Dw((.30,.80,.1),(.64,.83,.1)),1),prone_leg_curl=(prone,(.28,.62,0,1.18,14,12),Dw((1.06,.76,.1),(.66,1.24,.1),20),0),
 dead_hang=(hang,(0,1.38,0,1.38,18,2),NOA,1),ankle_mobility=(ank,(-.16,.85,0,1.0,-14,5),Dw((-.38,.44,.1),(-.08,.44,.1)),0),neck_iso=(neck,(.10,1.10,0,.47,-14,4),lambda c,n:Aw(c,(-.29,1.29,0),(-.12,1.29,0))+Aw(c,(.42,1.29,0),(.25,1.29,0)),1),
 band_ext_rotation=(bandrot,(-.02,1.20,.10,.72,-116,22),lambda c,n:(lambda p,q:Aw(c,tuple(p+v(0,-.21,.10)),tuple(q+v(0,-.21,.04)),-12))(Jp(brp(0))['gR'],Jp(brp(1))['gR']),0),forearm_rotation=(frot,(-.14,1.26,.12,.48,34,16),Dw((-.22,1.52,.36),(-.52,1.26,.36),22,True),0),
 finger_extension=(fing,(-.52,.90,.10,.27,190,6),lambda c,n:Aw(c,(-.375,.975,.1),(-.31,.995,.1))+Aw(c,(-.63,1.015,.1),(-.695,1.035,.1)),0))
CK=dict(bench_press=lambda X,J,r:('bench .445 back',mn(X,TRK),'grip',J['gR'].round(3),'chest top at bar',round(X[TRK&(abs(X[:,0]+.365)<.02),1].max()*100,1)),prone_leg_curl=lambda X,J,r:('bench .475 trunk',mn(X,TRK),'head',mn(X,HEAD),'shoulder y',J['sL'][1].round(3)),
 cardio_z2=lambda X,J,r:('seat 1.056 trunk low',mn(X,TRK)),ankle_mobility=lambda X,J,r:('wall 30.5: knee front',round(X[(abs(X[:,1]-J['kR'][1])<.06)&(X[:,2]>0),0].max()*100,1),'toes',round(X[(X[:,1]<.05)&(X[:,2]>0),0].max()*100,1),'hand',round(X[X[:,1]>1.2,0].max()*100,1)),
 neck_iso=lambda X,J,r:('forehead x',round(X[HEAD&(X[:,1]>1.24)&(X[:,1]<1.30)&(abs(X[:,2])<.02),0].max()*100,1),'gap hand-head cm',hh(X)),wrist_curl=lambda X,J,r:('bench .43: elbow',J['eR'].round(3),'knee',J['kR'].round(3)),reverse_wrist_curl=lambda X,J,r:('elbow',J['eR'].round(3)))
def hh(X):
    from scipy.spatial import cKDTree
    d=cKDTree(X[HEAD]).query(X[reg_r])[0];return [round(float(np.percentile(d,p))*100,1) for p in(0,25,50)]
reg_r=W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('finger','metac')) and b.endswith('.R') and not b.startswith('finger1')]].sum(1)>.7
mn=lambda X,m,i=1:round(X[m,i].min()*100,1)
if __name__=='__main__':run(NB,sys.argv[1:] or list(NB),chk=CK)
