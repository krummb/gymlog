from nb import *
from batch2 import cyl
import studio
def aim2(a,ks,d,deg):
    for k in ks:aim(a,k,d,deg)
def put(a,k,u,d):
    """upper arm along u, forearm along d (both exact)"""
    J=Jp(a);s_=J['s'+k];lu=np.linalg.norm(J['e'+k]-s_);lf=np.linalg.norm(J['w'+k]-J['e'+k]);u=nz(V(*u));d=nz(V(*d));r=list(a['arms'][k])
    for _ in range(3):
        J=Jp(a);w=J['s'+k]+u*lu+d*lf;r[0]=tuple(w);r[1]=tuple(u-d*.9);a['arms'][k]=tuple(r)
    return a
SY=[.086]
SUPL=v(-1,-.24,0)
@lru_cache(None)
def deadp(e):
    st=lambda q:((.455,.565,q*.10),(-.2,1,0),(.10,1,0));hy=SY[0]
    a=dict(hip=(0,hy,0),up=(-1,0,0),fwd=U,legs={'R':st(1),'L':((.895,.245,-.10),(0,1,0),(.2,1,0)) if e else st(-1)},arms={k:((-.478,.6,q*.19),(.3,0,q),U,(0,0,-q),.1) for k,q in LR},look=SUPL,press=(-.46,.06))
    aim(a,'L',v(0,1,.04),170)
    if e:a['arms']['R']=((-.9,.3,.17),(0,1,.3),(-1,.10,0),(0,0,-1),.1);aim(a,'R',v(-1,.30,0),170)
    else:aim(a,'R',v(0,1,-.04),170)
    return a
def dead(s,e):return deadp(e),({('abs',''):1} if e else {})
def brg(s,e):
    a=math.radians(BR[1]);up=v(-math.cos(a),-math.sin(a),0);h=v(-.47,BR[0],0)-up*.478;kn=h-up*TH*.999
    return dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((kn[0]+math.sqrt(max(SH_**2-(kn[1]-.076)**2,1e-4)),.076,q*.11),(0,1,0),(1,0,q*.06)) for k,q in LR},arms={k:((-.05,.034,q*.33),(-.2,-.1,q),(1,0,q*.1),D,-.10) for k,q in LR},look=v(-1,.32,0)),{('glute',''):1}
BR=[.074,25]
def f4(s,e):
    hy=SY[0];t=nz(v(-.50,.866,0));bk=v(.866,.5,0);h=v(0,hy,0);kn=h+t*TH;g=h+t*.26+bk*.098;an=h+t*(TH-.065)-bk*.100
    return dict(hip=h,up=(-1,0,0),fwd=U,legs={'L':(tuple(kn+v(.447,.03,-.11)),(-.6,1,0),(.10,1,0)),'R':((an[0],an[1],-.085),(.1,.45,1),(-.35,1,-.45))},arms={'R':((g[0],g[1],-.035),(.3,-.6,1),(-.05,.15,-1),tuple(-bk),.45),'L':((g[0]-.02,g[1]-.035,-.200),(.3,-.6,-1),(-.05,.15,1),tuple(-bk),.45)},look=SUPL),{('glute','R'):1,('gmed','R'):1}
def sham(s,e):
    hy=SY[0];a=math.radians(60);d=v(math.cos(a),math.sin(a),0);an=v(0,hy,.11)+d*.925;ft=v(-d[1],d[0],0)
    p=dict(hip=(0,hy,0),up=(-1,0,0),fwd=U,legs={'R':(tuple(an),(-1,.6,0),tuple(ft)),'L':((.925,.082,-.11),(0,1,0),(.12,1,0))},arms={k:((-.20,.50,.05+q*.05),(.2,-.6,q),(.72,.62,0),(-.62,.72,0),1) for k,q in LR},look=SUPL)
    J=Jp(p);b=an+d*.088+ft*.10
    for k,q in LR:
        w=J['g'+k];e_=b+v(0,0,q*.045)-d*.03;s.cone(w,e_,.009,.009,mat=3);s.cone(w,w+v(-.04,-.12,0),.009,.009,mat=3);s.cone(e_,b+v(0,0,q*.022)+d*.004,.011,.011,mat=3)
    s.cone(b-v(0,0,.022)+d*.004,b+v(0,0,.022)+d*.004,.011,.011,mat=3);return p,{('ham','R'):1}
def cst(s,e):
    wx=.50;a=math.radians(28);d=v(math.sin(a),math.cos(a),0);an=v(-.62,.076,.11);h=an+d*.928-v(0,0,.11);s.box(v(wx+.035,.88,-.10),v(.035,.88,.42))
    return dict(hip=h,up=d,fwd=v(d[1],-d[0],0),legs={'R':(tuple(an),(1,0,0),(1,0,0)),'L':((.05,.076,-.11),(1,.1,0),(1,0,0))},arms={k:((wx-.050,1.28,q*.19),(-.2,-1,q*.4),U,(1,0,0),-.17) for k,q in LR},look=v(.25,.97,0)),{('calf','R'):1}
def chl(s,e):
    c=math.radians(CH[1]);up=v(math.cos(c),math.sin(c),0)
    a=dict(hip=(CH[0],CH[2],0),up=up,fwd=v(up[1],-up[0],0),legs={k:((-.43,.052,q*.10),(1,.35,q*.35),(-1,-.12,0)) for k,q in LR},arms={k:((.6,.036,q*.19),(-.2,.6,q),(1,0,0),D,-.17) for k,q in LR},look=v(.98,-.16,0),bend=CH[3]);J=Jp(a)
    for k,q in LR:r=a['arms'][k];L=straight(160);dy=J['s'+k][1]-.036;a['arms'][k]=((J['s'+k][0]+math.sqrt(L*L-dy*dy),.036,q*.19),)+r[1:]
    return a,{('erec',''):1}
CH=[-.40,28,.275,72]
def hfl(s,e):
    h=v(0,.037+TH*math.cos(math.radians(15)),0);up=nz(v(-.174,.985,0))
    return dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={'R':((-TH*.2588-SH_*.999,.052,.10),(.6,-1,0),(-1,-.20,0)),'L':((.45,.076,-.11),(1,1,0),(1,0,0))},arms={k:((.30,.612,-.10+q*.045),(-.6,-.8,q*.9),(1,.02,0),D,-.05) for k,q in LR},look=U,bend=10),{('hipf','R'):1}
@lru_cache(None)
def thp(e):
    up=nz(v(-.99,TR[1],0));h=v(0,TR[0],0)
    a=dict(hip=h,up=up,fwd=Z3,legs={'R':((.50,.052,.36),(-1,0,1),(.15,0,1)),'L':((.50,.205,.36),(-1,0,1),(.15,0,1))},arms={'R':((-.47,.04,.5),(1,-.1,.3),(0,0,1),U,-.05),'L':((-.5,.3,.5),(.3,1,.2),(0,-.10,1),D,-.05)},look=v(-1,TR[2],0),twist=50 if e else 0,soft=[(v(.01,.90,-.01),.055,60)])
    J=Jp(a);aim(a,'R',v(0,(.058-J['sR'][1])/.52,1),169)
    if e:a['arms']['L']=((-.5,.4,-.5),(0,-.7,-.5),(-.1,.30,-.95),(0,.95,.30),.02);aim(a,'L',v(-.12,.33,-.93),168)
    else:J=Jp(a);aim(a,'L',v(0,(.118-J['sL'][1])/.52,.9),166)
    return a
TR=[.150,.10,-.12]
def thr(s,e):s.box(v(-.76,.086,.03),v(.13,.082,.21),.055);return thp(e),({('pec','L'):1,('fdelt','L'):1} if e else {})
BXH=.32
@lru_cache(None)
def lsup(e):
    aR=(-.22,BXH+.076,.10);dn=lambda q:((q*.24,.9,0),(q*.5,0,-1),(0,-1,.15),(-q,0,0),.35)
    a=dict(hip=(-.115,BXH+.076+legd(171),.075) if e else (0,.076+legd(174),0),up=nz(v(-.02 if e else -.06,1,.03 if e else .16)),fwd=Z3,legs={'R':(aR,(-.1,.2,1),(-.10,0,1)),'L':((.045,.415,.075),(.1,.2,1),(.12,-.25,1)) if e else ((.115,.076,-.03),(.1,0,1),(.12,0,1))},arms={k:dn(q) for k,q in RL})
    for k,q in RL:aim(a,k,v(q*.30,-1,.02),160)
    return a
def lsu(s,e):
    s.box(v(-.265,BXH-.035,.13),v(.165,.035,.26),.02)
    for z in(-.05,.31):s.box(v(-.265,(BXH-.07)/2,z),v(.12,(BXH-.07)/2,.025),mat=3)
    return lsup(e),({('quad','R'):1,('glute','R'):1,('gmed','R'):2} if e else {})
def lat(s,e):
    if e:h=v(LL[0],LL[1],LL[2]);t=math.radians(LL[3])
    else:h=v(.40,.076+legd(174),-.02);t=0
    up=v(0,math.cos(t),math.sin(t));fw=v(0,-up[2],up[1]);c=h+up*.375+fw*.199;ax=nz(up-fw*.080);c=c-fw*.008;top=c+ax*.10
    s.cone(c-ax*.12,top,.014,.014,mat=3);cyl(s,top,ax,.032,.062);cyl(s,c-ax*.10,ax,.032,.062)
    legs={'R':((LL[4],.076,0),(-.15,.2,1),(-.12,0,1)),'L':((.46,.076,0),(-.1,0,1),(.08,0,1))} if e else {'R':((.33,.076,0),(-.1,0,1),(-.08,0,1)),'L':((.46,.076,0),(.1,0,1),(.08,0,1))}
    return dict(hip=h,up=up,fwd=fw,legs=legs,arms={k:(tuple(c+ax*.020+v(q*.046,0,0)),(q*.45,-1,.05),tuple(ax+v(q*.36,0,0)),(-q,.36,0),.50) for k,q in RL},look=(0,.97,.25 if e else 0)),({('quad','R'):1,('glute','R'):1,('add',''):2} if e else {})
LL=[-.31,.655,-.345,40,-.46]
@lru_cache(None)
def skc():
    t=math.radians(37);up=v(math.cos(t),math.sin(t),0);fw=v(up[1],-up[0],0)
    def mk(hy):
        h=v(-.25,hy,0);b=h+up*.155-fw*.062;return dict(hip=h,up=up,fwd=fw,legs={k:((0,.076,q*.15),(1,0,q*.1),(1,0,q*.1)) for k,q in LR},arms={'R':(tuple(b+v(0,0,.095)),(-.6,1,.9),tuple(nz(v(0,0,-1)-up*.15)),tuple(-fw),.42),'L':(tuple(b-fw*.052+v(0,0,-.085)+up*.012),(-.6,1,-.9),tuple(nz(v(0,0,1)-up*.15)),tuple(fw),.50)},look=v(.42,.90,0))
    x=res(mk,lambda J,hy:[(ang(J['hR'],J['kR'],J['aR'])-107)/5],[.77],.01);return mk(*x)
def skch(s,e):return skc(),{('quad',''):1,('glute',''):1,('erec',''):2}
ST_=.50
def seat(s,h,up,fw,thighpad,x1):
    s.box(v((x1-.16)/2,ST_-.035,0),v((x1+.16)/2,.035,.21),.025);p=h+up*.33-fw*.125;s.box(p,v(.31,.032,.17),.025,X=up,Y=fw);s.cone(p-fw*.03,v(-.24,.04,0),.026,.026,mat=2);s.box(v(.0,.24,0),v(.035,.22,.035),mat=3)
    s.box(v(.08,.02,0),v(.40,.02,.035),mat=3)
    for x in(-.30,.46):s.box(v(x,.02,0),v(.03,.02,.26),mat=3)
    for q in(-1,1):s.cone(v(.02,ST_-.02,q*.25),v(.02,ST_+.075,q*.25),.013,.013,mat=3);s.cone(v(.02,ST_-.02,q*.25),v(.02,ST_-.035,q*.16),.013,.013,mat=3)
def legm(e,ka,pull):
    b=math.radians(180-ka);h=v(0,ST_+.083,0);up=nz(v(-.17,.985,0));fw=v(up[1],-up[0],0);kn=v(TH*.999,ST_+.075,0);d=v(math.cos(b),-math.sin(b),0);an=kn+d*SH_*.999;fr=v(-d[1],d[0],0);ft=nz(fr+d*(.10 if pull else .30))
    a=dict(hip=h,up=up,fwd=fw,legs={k:((an[0],an[1],q*.11),(.3,1,0),tuple(ft)) for k,q in LR},arms={k:(grip((.02,ST_+.06,q*.25),(.35,-.93,0),(0,0,-q)),(-1,-.1,q*.5),(.35,-.93,0),(0,0,-q),1) for k,q in LR},look=v(.0,1,0));return a,kn,d,fr,an,h,up,fw
def lever(s,kn,r):
    z=-.235;pv=kn+v(0,0,z);cyl(s,pv,(0,0,1),.02,.05,3);s.cone(pv,r+v(0,0,z),.018,.018,mat=2);s.cone(r+v(0,0,.19),r+v(0,0,z),.012,.012,mat=3)
    for q in(-1,1):s.cone(r+v(0,0,q*.11-.065),r+v(0,0,q*.11+.065),.040,.040,mat=3)
    s.cone(pv-v(0,0,.02),v(.30,.04,z-.02),.022,.022,mat=2);s.box(v(.38,.02,z-.02),v(.25,.02,.03),mat=3)
def scurl(s,e):
    a,kn,d,fr,an,h,up,fw=legm(e,85 if e else 168,1);seat(s,h,up,fw,0,.17);r=an-d*.045-fr*SC[0];lever(s,kn,r)
    t=v(.345,ST_+.079+SC[1],0);s.cone(t-v(0,0,.20),t+v(0,0,.20),.040,.040,mat=3);s.cone(t-v(0,0,.20),kn-v(0,0,.235),.014,.014,mat=2);return a,({('ham',''):1} if e else {})
SC=[.082,.090]
def bfr(s,e):
    a,kn,d,fr,an,h,up,fw=legm(e,167 if e else 90,0);seat(s,h,up,fw,0,.34);r=an-d*.050+fr*BF[0];lever(s,kn,r)
    for q in(-1,1):s.cone(v(BF[1]-.0,ST_+BF[2],q*.095),v(BF[1]+.03,ST_+BF[2],q*.095),BF[3],BF[3]-.004,mat=2)
    return a,({('quad',''):1} if e else {})
BF=[.080,.150,.105,.093]
@lru_cache(None)
def sxp(e):
    d=v(0,math.sin(math.radians(45 if e else -38)),-math.cos(math.radians(45 if e else -38)));pn=v(0,d[2],-d[1])
    a=dict(hip=(0,SX[0],0),up=nz(v(-.99,SX[1],0)),fwd=(0,0,-1),legs={'L':((.74,.052,-.06),(.2,0,-1),(.35,0,-1)),'R':((.74,.165,-.06),(.2,0,-1),(.35,0,-1))},arms={'R':((-.2,.5,-.2),(1,0,0),tuple(d),tuple(pn),1),'L':((-.72,.085,-.10),(-.1,.30,-1),(-1,0,.25),U,.05)},look=v(-1,SX[2],0))
    put(a,'R',v(1,SX[3],-.05),d);return a
SX=[.160,.09,.10,-.20]
def sxr(s,e):
    a=sxp(e);c=Jp(a)['gR'];dumb(s,c,(1,0,0),.038,.030);return a,({('infra','R'):1} if e else {})
studio.FRONT|={'seated_leg_curl','bfr_leg_extension','lateral_step_up','db_side_ext_rotation','thoracic_rotation'}
ND=dict(dead_bug=(dead,(-.10,.42,0,1.26,10,24),lambda c,n:Aw(c,(1.0,.68,-.1),(1.0,.38,-.1))+Aw(c,(-.76,.84,.17),(-1.06,.54,.17),-16),0),glute_bridge_hold=(brg,(-.03,.32,0,.90,14,5),Dw((-.03,.52,0),(-.03,.74,0)),1),
 figure4_stretch=(f4,(-.14,.36,.05,.80,55,22),Dw((.08,.80,-.09),(-.26,.82,-.09)),1),supine_hamstring=(sham,(.07,.55,0,1.08,-14,9),Dw((.46,1.20,.09),(.12,1.22,.09),-8),1),calf_stretch=(cst,(-.10,.80,0,.98,-14,5),Dw((-.66,.98,0),(-.36,.98,0)),1),
 childs_pose=(chl,(.10,.26,0,.86,-14,14),Dw((-.28,.58,0),(-.62,.55,0)),1),hip_flexor_stretch=(hfl,(.0,.68,0,.86,24,6),Dw((-.34,.56,.1),(-.12,.56,.1)),1),thoracic_rotation=(thr,(-.18,.26,-.10,1.06,30,34),Dw((-.98,.20,.42),(-1.0,.50,-.42),-24),0),
 lateral_step_up=(lsu,(-.03,1.02,0,1.16,-135,9),Dw((-.47,.82,.43),(-.47,1.20,.43)),0),db_lateral_lunge=(lat,(0,.90,-.05,1.02,-20,8),lambda c,n:Aw(c,(-.02,1.72,-.1),(-.50,1.50,-.1),12,True),0),skating_crouch_hold=(skch,(.02,.68,0,.86,-30,8),NOA,1),
 seated_leg_curl=(scurl,(.26,.68,0,.84,-20,4),Dw((1.10,.50,0),(.80,.06,0),-16),0),db_side_ext_rotation=(sxr,(.03,.24,-.06,.98,35,50),lambda c,n:(lambda p,q:Aw(c,tuple(p+v(.17,0,-.03)),tuple(q+v(.17,.03,-.03)),-16))(Jp(sxp(0))['gR'],Jp(sxp(1))['gR']),0),bfr_leg_extension=(bfr,(.26,.68,0,.84,-20,15),Dw((.80,.10,0),(1.08,.44,0),16),0))
mn=lambda X,m,i=1:round(X[m,i].min()*100,1)
low=lambda X,J,r:('trunk',mn(X,TRK),'head',mn(X,HEAD),'feet',mn(X,FEET))
CK={n:low for n in ND};CK['childs_pose']=lambda X,J,r:low(X,J,r)+('hip-ankle cm',round(np.linalg.norm(J['hR']-J['aR'])*100),'knee y',J['kR'][1].round(3))
CK['bfr_leg_extension']=lambda X,J,r:low(X,J,r)+('thigh at band y',*(round(f*100-ST_*100,1) for f in (lambda m:(X[m,1].min(),X[m,1].max()))((abs(X[:,0]-BF[1]-.015)<.012)&(abs(X[:,2])>.03)&(abs(X[:,2])<.2)&(X[:,1]<.72))),'z',*(lambda m:(X[m,2].min().round(3),X[m,2].max().round(3)))((abs(X[:,0]-BF[1]-.015)<.012)&(X[:,2]>.0)&(X[:,2]<.21)&(X[:,1]<.66)))
if __name__=='__main__':run(ND,sys.argv[1:] or list(ND),chk=CK)
