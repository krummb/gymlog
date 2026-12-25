from nb import *
from batch2 import cyl,ST
from batch4 import plates
import studio
@lru_cache(None)
def pallp(e):
    a=dict(hip=(0,1.003,0),up=U,fwd=Z3,legs={k:((q*.18,.076,0),(q*.1,0,1),(q*.15,0,1)) for k,q in RL},arms={k:((q*.036,1.36,.19),(q,-.7,-.2),(0,0,1),(-q,0,0),.8) for k,q in RL})
    if e:
        for k,q in RL:aim(a,k,v(-q*.158,-.10,.52),167)
    return a
def pallof(s,e):
    a=pallp(e);J=Jp(a);h=(J['gL']+J['gR'])/2;s.cone(h-v(0,.06,0),h+v(0,.06,0),.014,.014,mat=3);cab(s,h,(.97,1.36,.20));s.box(v(1.05,1.05,.20),v(.04,1.05,.04));s.box(v(1.05,.02,.20),v(.18,.02,.24));cyl(s,(.99,1.36,.20),(0,0,1),.02,.05);return a,({('obl',''):1,('abs',''):1} if e else {})
@lru_cache(None)
def facep(e):
    a=dict(hip=(0,1.002,0),up=v(-.03,1,0),fwd=(1,0,0),legs={k:((0,.076,q*.13),(1,0,0),(1,0,q*.08)) for k,q in LR},arms={k:((.115,1.705,q*.265),(-.35,.10,q),(.05,.85,q*.30),(.15,.05,-q),1) if e else ((.5,1.5,q*.06),(-.2,-1,q*.5),(1,.05,0),(0,0,-q),1) for k,q in LR})
    if not e:
        for k,q in LR:aim(a,k,v(1,.05,-q*.26),168)
    return a
def fpull(s,e):
    a=facep(e);J=Jp(a);kn=v(.46,1.66,0) if e else v(J['gL'][0]+.17,1.55,0)
    for k,q in LR:h=J['g'+k];s.cone(kn,h,.012,.012,mat=3);s.cone(h,h-nz(kn-h)*.05,.02,.02,mat=3)
    cab(s,kn,(1.22,1.60,0));stack(s,1.22,1.60);return a,({('rdelt',''):1,('rhom',''):2} if e else {})
@lru_cache(None)
def bdp(e):
    wx=.50
    def mk(t,hx):
        up=v(math.cos(t),math.sin(t),0);h=v(hx,.037+TH*.997,0)
        return dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((-SH_+hx,.052,q*.10),(1,-.5,0),(-1,-.20,0)) for k,q in LR},arms={k:((wx,.034,q*.19),(-1,0,q*.35),(1,0,q*.05),D,-.17) for k,q in LR},look=v(.98,.12,0))
    x=res(mk,lambda J,t,hx:[(ang(J['sR'],J['eR'],J['wR'])-168)/8+20*np.linalg.norm(J['wR']-v(wx,.034,.19)),(J['sR'][0]-wx)*12,hx*4],[.15,0]);a=mk(*x)
    if e:
        a=dict(a);a['arms']=dict(a['arms']);a['legs']=dict(a['legs']);h=a['hip'];a['legs']['L']=(h+v(-.932*.998,.012,-.10),(0,-1,0),(-.45,-.9,0));a['arms']['R']=((1,.6,.18),(0,-1,.2),(1,.03,0),(0,0,-1),0);aim(a,'R',v(1,.03,0),171)
    return a
def bdog(s,e):return bdp(e),({('glute','L'):1} if e else {})
@lru_cache(None)
def bulp(e):
    h=v(-.187,.527,0) if e else v(-.055,.935,0);up=nz(v(.26,.966,0)) if e else nz(v(.12,.99,0))
    a=dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={'R':((.24,.076,.10),(1,0,0),(1,0,.05)),'L':((-.88,.492,-.10),(.3,-1,0),(-1,-.20,0))},arms={k:((0,0,0),(-1,0,q*.3),D,(0,0,-q),1) for k,q in LR},look=v(.10,1,0));cs={}
    for k,q in LR:sx=Jp(a)['s'+k][0];cs[k]=togrip(a,k,lambda y,q=q,sx=sx:(sx+.01,y,q*.275),.40 if e else .8,171)
    return a,cs
def bulg(s,e):
    a,cs=bulp(e)
    for c in cs.values():dumb(s,c,(1,0,0),.045,.045)
    s.box(v(-.97,.40,-.09),v(.15,.04,.30),.025);s.box(v(-.97,.18,-.09),v(.03,.18,.03),mat=3);s.box(v(-.97,.02,-.09),v(.15,.02,.2),mat=3);return a,({('quad','R'):1,('glute','R'):1} if e else {})
@lru_cache(None)
def calfp(e):
    ft=nz(v(.80,-.60,0) if e else v(.94,.34,0));dn=v(ft[1],-ft[0],0);an=v(.535,.092,0)-ft*.125-dn*.066
    a=dict(hip=(0,.522,0),up=U,fwd=(1,0,0),legs={k:((an[0],an[1],q*.11),(1,1,0),tuple(ft)) for k,q in LR},arms={k:((.35,.70,q*.14),(-.6,-1,q*.5),(1,-.25,0),D,.30) for k,q in LR});J=Jp(a);kn=(J['kL']+J['kR'])/2;hp=(J['hL']+J['hR'])/2;t=nz(kn-hp);n=v(-t[1],t[0],0);pd=kn-t*.075+n*.112
    for k,q in LR:r=a['arms'][k];a['arms'][k]=((pd[0]-.10,pd[1]+.062,q*.14),)+r[1:]
    return a,pd
def calf(s,e):
    a,pd=calfp(e);s.cone(pd-v(0,0,.22),pd+v(0,0,.22),.042,.042,mat=3);pv=v(1.06,.46,0);w=v(.84,pd[1]+.06,0);s.cone(pd+v(.03,.03,0),w,.022,.022,mat=2);s.cone(w,pv,.022,.022,mat=2);s.cone(w-v(0,0,.26),w+v(0,0,.26),.014,.014,mat=3)
    for q in(-1,1):cyl(s,w+v(0,0,q*.20),(0,0,1),.022,.15)
    s.box(v(-.02,.405,0),v(.19,.035,.19),.025);s.box(v(-.02,.20,0),v(.03,.19,.03),mat=3);s.box(v(.53,.043,0),v(.055,.043,.24),.01);s.box(v(.42,.018,0),v(.70,.018,.035),mat=3);s.box(v(1.06,.24,0),v(.03,.22,.03));s.box(v(-.25,.018,0),v(.03,.018,.25),mat=3);s.box(v(1.09,.018,0),v(.03,.018,.25),mat=3);return a,({('calf',''):1} if e else {})
def hthr(s,e):
    sh=v(-.478,.480,0);h=v(0,.505,0) if e else v(-.072,.262,0);up=nz(sh-h);h=sh-up*.478;fw=v(up[1],-up[0],0);b=h+fw*HT[0]+up*.045
    s.cone(b-v(0,0,.17),b+v(0,0,.17),.042,.042,mat=3);plates(s,b,.66,.17);s.box(v(-.485,.355,0),v(.14,.04,.42),.025)
    for q in(-1,1):s.box(v(-.485,.16,q*.32),v(.03,.16,.03),mat=3);s.box(v(-.485,.02,q*.32),v(.16,.02,.03),mat=3)
    return dict(hip=h,up=up,fwd=fw,legs={k:((.485,.076,q*.13),(.4,1,0),(1,0,q*.1)) for k,q in LR},arms={k:(grip(b+v(0,0,q*.33),(1,-.12,0),D),(-.5,-.2,q),(1,-.12,0),D,.9) for k,q in LR},look=v(-.80,.60,0)),({('glute',''):1} if e else {})
HT=[.150]
def bext(s,e):
    L=nz(v(.66,.75,0));F_=v(L[1],-L[0],0);an=v(-.52,.30,0);h=an+L*.930;up=L if e else nz(v(.90,-.44,0));fw=v(up[1],-up[0],0);c=h+up*.335+fw*BE[0]
    p=h-L*.16+F_*.150;s.box(p,v(.13,.035,.17),.025,X=L,Y=F_);s.cone(p+F_*.03,v(.42,.05,0),.025,.025,mat=2);s.cone(p-L*.05+F_*.03,v(-.20,.05,0),.025,.025,mat=2);s.box(v(-.12,.025,0),v(.64,.025,.035),mat=3)
    for x in(-.74,.50):s.box(v(x,.025,0),v(.03,.025,.26),mat=3)
    f=an-L*.095+F_*.05;s.box(f,v(.14,.012,.17),.008,X=F_,Y=L);s.cone(f,v(-.58,.05,0),.022,.022,mat=2);r=an-F_*.082+L*.03;s.cone(r-v(0,0,.18),r+v(0,0,.18),.036,.036,mat=3)
    ar={'R':(c+fw*.058+up*.012-v(0,0,.025),tuple(-up*.9+v(0,0,1)),tuple(nz(up*.42-v(0,0,1))),tuple(-fw),.05),'L':(c+fw*.092-up*.030+v(0,0,.025),tuple(-up*.9-v(0,0,1)),tuple(nz(up*.42+v(0,0,1))),tuple(-fw),.05)}
    ar={'R':(h+up*.365+fw*.150+v(0,0,-.030),tuple(-up*.7+fw+v(0,0,.4)),tuple(nz(up*.55-v(0,0,1))),tuple(-fw),.12),'L':(h+up*.400+fw*.178+v(0,0,.075),tuple(-up*.7+fw-v(0,0,.4)),tuple(nz(up*.60+v(0,0,1)-fw*.05)),tuple(-fw),.12)}
    return dict(hip=h,up=up,fwd=fw,legs={k:(tuple(an+v(0,0,q*.10)),tuple(F_),tuple(F_)) for k,q in LR},arms=ar),({('erec',''):1} if e else {})
BE=[.165]
@lru_cache(None)
def srowp(e):
    a=dict(hip=(0,.445,0),up=v(-.02,1,0),fwd=(1,0,0),legs={k:((.825,.365,q*.11),(0,1,0),(.35,.94,0)) for k,q in LR},arms={k:((.150,.715,q*.085),(-1,-.35,q*.25),(1,-.03,0),(0,0,-q),1) for k,q in LR})
    if not e:
        for k,q in LR:aim(a,k,v(1,-.20,-q*.27),170)
    return a
def srow(s,e):
    a=srowp(e);J=Jp(a);g=(J['gL']+J['gR'])/2
    for k,q in LR:c=J['g'+k];s.cone(c+v(0,-.045,0),c+v(0,.045,0),.012,.012,mat=3);s.cone(c,g+v(.09,0,0),.008,.008,mat=3)
    cab(s,g+v(.09,0,0),(1.44,.62,0));stack(s,1.44,.62,0,1.5);s.box(v(.10,.325,0),v(.42,.035,.16),.025)
    for x in(-.24,.42):s.box(v(x,.15,0),v(.03,.14,.03),mat=3)
    X=nz(v(.35,.94,0));s.box(v(.918,.335,0),v(.17,.014,.21),.008,X=X,Y=v(-X[1],X[0],0));s.box(v(.58,.02,0),v(.89,.02,.04),mat=3);return a,({('lat',''):1,('rhom',''):1,('bi',''):2} if e else {})
@lru_cache(None)
def incp(e):
    up=nz(v(-.866,.5,0));fw=v(.5,.866,0);h=v(0,.525,0);sh=h+up*.478
    a=dict(hip=h,up=up,fwd=fw,legs={k:((.45,.076,q*.235),(1,1,0),(1,0,q*.25)) for k,q in LR},arms={k:((0,0,0),(.35,-1,q*.75),U,(1,0,0),1) for k,q in LR},look=v(-.80,.60,0));cs={}
    for k,q in LR:
        if e:cs[k]=togrip(a,k,lambda y,q=q:(sh[0]-.0,y,q*.205),1.4,170)
        else:c=v(sh[0]+.15,sh[1]+.17,q*.385);cs[k]=c;a['arms'][k]=(grip(c,U,(1,0,0)),)+a['arms'][k][1:]
    return a,cs,h,up,fw
def incl(s,e):
    a,cs,h,up,fw=incp(e)
    for c in cs.values():dumb(s,c,(0,0,1),.045,.05)
    p=h+up*.38-fw*.122;s.box(p,v(.44,.032,.145),.025,X=up,Y=fw);s.box(v(.09,.402,0),v(.17,.035,.145),.025);s.cone(p+up*.1,v(-.64,.04,0),.024,.024,mat=2);s.cone(v(.08,.37,0),v(.10,.04,0),.026,.026,mat=2);s.box(v(-.27,.02,0),v(.45,.02,.03),mat=3)
    for x in(-.70,.14):s.box(v(x,.02,0),v(.03,.02,.22),mat=3)
    return a,({('upec',''):1} if e else {})
@lru_cache(None)
def rfp(e):
    a=dict(hip=(0,.547,0),up=U,fwd=(0,0,-1),legs={k:((q*.29,.076,-.38),(q*.4,1,-.3),(q*.3,0,-1)) for k,q in LR},arms={})
    for k,q in LR:
        d=nz(v(q*.965,.0,.16) if e else v(-q*.17,.0,-1));m=nz(np.cross(v(0,1,0),d))*(-q);a['arms'][k]=((q*.5,1,0),(0,.0,1) if e else (q,0,0),tuple(d),tuple(m),1)
    for k,q in LR:aim(a,k,v(*a['arms'][k][2]),158)
    return a
def rfly(s,e):
    a=rfp(e);J=Jp(a)
    for k,q in LR:g=J['g'+k];s.cone(g-v(0,.07,0),g+v(0,.07,0),.014,.014,mat=3);t=v(g[0],1.42,g[2]);s.cone(g+v(0,.07,0),t,.018,.018,mat=2);s.cone(t,v(q*.05,1.46,-.26),.02,.02,mat=2)
    s.box(v(0,.43,-.02),v(.15,.035,.17),.025);s.box(v(0,.22,-.02),v(.03,.20,.03),mat=3);s.box(v(0,.88,RF[0]),v(.12,.17,.028),.025);s.box(v(0,.75,-.31),v(.04,.75,.04));s.cone(v(0,.88,RF[0]-.02),v(0,.88,-.31),.02,.02,mat=3);s.box(v(0,.02,-.12),v(.04,.02,.35),mat=3);s.box(v(0,.02,-.45),v(.28,.02,.04),mat=3);s.box(v(0,.02,.2),v(.2,.02,.03),mat=3);return a,({('rdelt',''):1,('rhom',''):2} if e else {})
RF=[-.165]
BH=2.50
@lru_cache(None)
def hkp(e):
    up=nz(v(-.37,.93,0)) if e else v(0,1,0);fw=v(up[1],-up[0],0);pn=(1,0,0)
    def mk(hx,hy):
        h=v(hx,hy,0);an=h+(v(.44,-.38,0) if e else v(.02,-.922,0))
        return dict(hip=h,up=up,fwd=fw,legs={k:((an[0],an[1],q*.09),(.6,1,0) if e else (1,0,0),(.8,-.6,0) if e else (.55,-.83,0)) for k,q in LR},arms={k:(grip((0,BH,q*.235),U,pn),(-.3,0,q),U,pn,1) for k,q in LR},bend=26 if e else 0,look=v(.05,1,0))
    x=res(mk,lambda J,hx,hy:[(ang(J['sR'],J['eR'],J['wR'])-172)/8+20*np.linalg.norm(J['gR']-v(0,BH,.235)),(J['sR'][0]+.03)*10],[.10 if e else 0,1.28],.01);return mk(*x)
def hkr(s,e):
    s.cone(v(0,BH,-.60),v(0,BH,.60),.0145,.0145,mat=3)
    for q in(-1,1):s.box(v(0,BH/2+.01,q*.62),v(.03,BH/2+.01,.03));s.box(v(0,.02,q*.62),v(.25,.02,.04))
    return hkp(e),({('abs',''):1} if e else {})
studio.FRONT|={'db_bulgarian','calf_raise','incline_db_press','seated_row','hip_thrust'}
NC=dict(pallof_press=(pallof,(.24,1.0,.10,1.22,48,9),Dw((0,1.10,.22),(0,1.10,.66),0,True),0),face_pull=(fpull,(.40,1.07,0,1.17,-38,9),Dw((.78,1.84,0),(.38,1.86,0)),0),bird_dog=(bdog,(.10,.46,0,1.27,166,20),Dw((-.70,.80,-.1),(-1.06,.80,-.1)),0),
 db_bulgarian=(bulg,(-.28,.86,0,1.06,-16,6),Dw((.54,1.05,0),(.54,.65,0),0,True),0),calf_raise=(calf,(.38,.70,0,.88,-16,8),Dw((.20,.06,.12),(.22,.29,.12)),0),hip_thrust=(hthr,(-.04,.50,0,.98,-26,2),Dw((0,.84,0),(0,1.08,0)),0),
 back_extension=(bext,(.10,.88,0,1.02,-10,7),Dw((.98,.86,0),(.80,1.50,0),14,True),0),seated_row=(srow,(.64,.66,0,1.20,-24,9),Dw((.66,1.06,0),(.28,1.06,0)),0),incline_db_press=(incl,(-.14,.76,0,1.06,46,26),Dw((-.90,1.12,0),(-.90,1.48,0)),0),
 reverse_fly=(rfly,(0,.88,-.05,1.04,22,24),lambda c,n:Aw(c,(.38,1.18,-.58),(.84,1.18,-.22),-10)+Aw(c,(-.38,1.18,-.58),(-.84,1.18,-.22),10),0),hanging_knee_raise=(hkr,(.08,1.36,0,1.38,38,3),Dw((.86,1.12,.1),(.84,1.50,.1)),0))
mn=lambda X,m,i=1:round(X[m,i].min()*100,1)
CK=dict(back_extension=lambda X,J,r:('line',round(ang((J['sL']+J['sR'])/2,J['hip'],(J['aL']+J['aR'])/2))),seated_row=lambda X,J,r:('seat .36 body',mn(X,TRK)),hip_thrust=lambda X,J,r:('bench .395 back',mn(X,TRK),'shin lean',round(math.degrees(math.atan2(J['kR'][0]-J['aR'][0],J['kR'][1]-J['aR'][1])))),
 calf_raise=lambda X,J,r:('seat .44 body',mn(X,TRK),'foot low',mn(X,FEET)),reverse_fly=lambda X,J,r:('pad -13.7: chest',mn(X,TRK&(X[:,1]>.75)&(X[:,1]<1.05),2),'elbow/shoulder y',J['eR'][1].round(3),J['sR'][1].round(3)),
 db_bulgarian=lambda X,J,r:('thigh above level',round(math.degrees(math.asin((J['hR'][1]-J['kR'][1])/TH))),'back knee low',mn(X,X[:,0]<-.2)),incline_db_press=lambda X,J,r:('seat .437 body',mn(X,TRK&(X[:,0]>-.1))),bird_dog=lambda X,J,r:('leg',J['aL'].round(2),'hand',J['wR'].round(2),'shoulder',J['sR'].round(2)),
 hanging_knee_raise=lambda X,J,r:('knee/hip y',J['kR'][1].round(2),J['hR'][1].round(2),'start feet low',round(r[0][0][:,1].min()*100)))
if __name__=='__main__':run(NC,sys.argv[1:] or list(NC),chk=CK)
