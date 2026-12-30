from nb import *
from batch2 import cyl,ST
def sidebody(point,by):
    """side plank on the right forearm; the inside of the top knee or ankle rests at height by"""
    f=nz(v(.35,0,.94));ln=TH if point=='k' else (TH+SH_)
    def mk(th,hy):
        up=v(-math.cos(th),math.sin(th),0);lf=np.cross(up,v(0,0,1));hip=v(0,hy,0);hR,hL=hip-lf*.11,hip+lf*.11;sx=-.478*math.cos(th);wr=v(sx-.02,.036,0)+f*LA[1]*.995
        kL=hL-up*TH
        L=((kL[0]+.05,kL[1]-.005,-.452),(.7,0,.7),(.30,0,-1)) if point=='k' else (hL-up*(TH+SH_)*.9985,(0,0,1),(.12,0,1))
        return dict(hip=hip,up=up,fwd=(0,0,1),legs={'R':(hR-up*(TH+SH_)*.997-lf*.05+v(0,0,.06),(0,0,1),(.12,-.05,1)),'L':L},arms={'R':(wr,(0,-1,0),f,(0,-1,0),-.10),'L':(hip+up*.150+lf*.176+v(0,0,.020),(-.1,1,-.25),nz(up*-.92+v(0,0,.36)-lf*.06),-lf,.06)},look=up)
    x=res(mk,lambda J,th,hy:[(J[('kL' if point=='k' else 'aL')][1]-by)*20,(J['eR'][1]-.040)*20,(J['eR'][0]-J['sR'][0])*4],[.1,.45]);return mk(*x)
@lru_cache(None)
def cs_():return sidebody('k',.512)
@lru_cache(None)
def cl_():return sidebody('a',.500)
def benchz(s,x,z0,z1,top=.46):
    s.box(v(x,top-.035,(z0+z1)/2),v(.14,.035,(z1-z0)/2),.025)
    for z in(z0+.10,z1-.10):s.box(v(x,(top-.07)/2,z),v(.022,(top-.07)/2,.022),mat=3);s.box(v(x,.018,z),v(.15,.018,.022),mat=3)
def cops(s,e):benchz(s,.50,-.68,.26);return cs_(),{('add','L'):1,('obl','R'):2}
def copl(s,e):benchz(s,.90,-.45,.28);return cl_(),{('add','L'):1,('obl','R'):2}
def ball(s,e):
    r=.275;sx,sy=-.36,.097
    if e:a=math.radians(45);b=math.radians(-22.4)
    else:a=b=math.radians(20.3)
    hip=v(sx+.478*math.cos(a),sy+.478*math.sin(a),0);kn=hip+TH*v(math.cos(a),math.sin(a),0);an=kn+SH_*.999*v(math.cos(b),math.sin(b),0);up=v(-math.cos(a),-math.sin(a),0)
    bc=an[0] if e else an[0]+.03;s.cone(v(bc,r,0),v(bc,r,.001),r,r,mat=4)
    return dict(hip=hip,up=up,fwd=v(up[1],-up[0],0),legs={k:((an[0],an[1],q*.10),(-.6,1,0),(.985,-.174,0) if e else (-.25,1,0)) for k,q in LR},arms={k:((sx+.38,.034,q*.47),(0,.1,q),(1,0,q*.35),D,-.17) for k,q in LR},look=v(-1,1.05,0) if e else v(-1,.24,0)),({('ham',''):1,('glute',''):2} if e else {})
def balance(s,e):
    s.ell(v(0,.045,.03),(.30,.185,.30),v(1,0,0),v(0,1,0),mat=4,k=0);cyl(s,(0,.028,.03),(0,1,0),.022,.325,3)
    return dict(hip=v(.075,1.218,-.03),up=v(-.03,1,.05),fwd=Z3,legs={'R':((0,.303,0),(0,0,1),(0,0,1)),'L':((.20,.64,-.34),(0,0,1),(0,-.75,.6))},arms={'R':((-.55,1.33,.10),(-.2,-.5,-1),(-.8,-.45,.3),D,.12),'L':((.66,1.33,.10),(.2,-.5,-1),(.8,-.45,.3),D,.12)}),{('calf','R'):1,('tib','R'):1,('gmed','R'):2}
@lru_cache(None)
def boundp(q):
    K='LR' if q>0 else 'RL';m=lambda x,y,z:(q*x,y,z)
    def mk(hy):return dict(hip=v(q*.15,hy,-.27),up=v(q*.02,.84,.54),fwd=v(0,-.5,.85),legs={K[0]:(m(.25,.076,0),(q*.05,0,1),(q*.1,0,1)),K[1]:(m(-.16,.36,-.60),(0,-.2,1),(0,-.8,-.5))},arms={K[1]:(m(.12,.93,.30),(-q*.6,-1,0),(q*.8,.1,.5),(0,-.5,-1),.15),K[0]:(m(.64,.96,-.22),(q*.5,-.3,-1),(q*.6,-.5,-.5),(0,-.6,1),.15)},look=v(0,.97,.25))
    return mk(res(mk,lambda J,hy:[(ang(J['h'+K[0]],J['k'+K[0]],J['a'+K[0]])-112)/5],[.80],.01)[0]),K
def bound(s,e):a,K=boundp(1 if e else -1);return a,({('glute',K[0]):1,('gmed',K[0]):1,('quad',K[0]):1} if e else {})
@lru_cache(None)
def slidep(e):
    def mk(hy,ax):return dict(hip=v(-.02,hy,-.27),up=v(0,.84,.54),fwd=v(0,-.5,.85),legs={'R':((-.10,.076,0),(-.05,0,1),(-.05,0,1)),'L':((ax,.100,-.02),(.1,.15,1),(.12,0,1))},arms={'R':((-.075,.99,.30),(-1,-1,0),(.5,.5,.6),(1,0,0),.35),'L':((.055,.985,.32),(1,-1,0),(-.5,.5,.6),(-1,0,0),.35)},look=v(0,.97,.25))
    f=lambda J,hy,ax:[(ang(J['hR'],J['kR'],J['aR'])-107)/5,(ang(J['hL'],J['kL'],J['aL'])-168)/8 if e else (ax-.09)*9]
    x=res(mk,f,[.78,.62 if e else .09],.01);return mk(*x),x[1]
def slide(s,e):a,ax=slidep(e);cyl(s,(ax+.005,.012,.04),(0,1,0),.012,.14);return a,({('glute','R'):1,('quad','R'):1,('add','L'):2} if e else {})
def tibr(s,e):
    ft=(.82,.57,0) if e else(1,0,0);ay=.082 if e else .076;hx=TB[0];hy=ay+math.sqrt((.9345)**2-(.35-hx)**2);s.box(v(-.035,1.0,-.12),v(.035,1.0,.42))
    return dict(hip=v(hx,hy,0),up=v(TB[1],1,0),fwd=v(1,-TB[1],0),legs={k:((.35,ay,q*.10),(1,0,0),ft) for k,q in LR},arms={k:((hx-.02,hy-.07,q*.30),(-1,0,q*.35),D,(-1,0,0),.12) for k,q in LR}),({('tib',''):1} if e else {})
TB=[.086,-.010]
@lru_cache(None)
def sapdp(e):
    up=nz(v(.5,.866,0));a=dict(hip=v(-.14,.985,0),up=up,fwd=v(.866,-.5,0),legs={k:((0,.076,q*.11),(1,0,0),(1,0,0)) for k,q in LR},arms={},look=v(.42,.9,0));t=math.radians(-98 if e else 48);u=v(math.cos(t),math.sin(t),0)
    for k,q in LR:a['arms'][k]=((.5,1.2,q*.1),(-.5,-.4,q*.9),tuple(u+v(.12,0,0)),(0,0,-q),.95)
    for k,q in LR:aim(a,k,u-v(0,0,q*.16),163)
    return a
def sapd(s,e):
    a=sapdp(e);J=Jp(a);pul=v(.86,2.14,0);hc=[J['gL'],J['gR']];m=(hc[0]+hc[1])/2;k=m+nz(pul-m)*.17
    for c in hc:s.cone(k,c-nz(k-c)*.05,.013,.013,mat=3);s.cone(c-nz(k-c)*.05,c-nz(k-c)*.075,.022,.022,mat=3)
    s.cone(k,pul,.006,.006,mat=3);cyl(s,pul+v(.04,0,0),(0,0,1),.02,.05);s.box(v(.99,1.15,0),v(.04,1.15,.04));s.box(v(.94,2.24,0),v(.09,.03,.03));s.box(v(.99,.02,0),v(.18,.02,.24));return a,({('lat',''):1,('tri',''):2} if e else {})
def pun(s,e):
    a,h=pup(s,not e);return a,({('lat',''):1} if e else {})
@lru_cache(None)
def rowerp():
    up=nz(v(.26,.966,0));a=dict(hip=v(0,.466,0),up=up,fwd=v(.966,-.26,0),legs={k:((.74,.285,q*.09),(0,1,0),(.55,.83,0)) for k,q in LR},arms={k:((.65,.83,q*.13),(-.1,-1,q*.5),(1,-.06,0),(-.06,-1,0),1) for k,q in LR},look=v(.12,.99,0))
    for k,q in LR:aim(a,k,v(1,-.10,-q*.13),171)
    return a
def rower(s,e):
    a=rowerp();J=Jp(a);c=(J['gL']+J['gR'])/2;s.cone(c-v(0,0,.24),c+v(0,0,.24),.015,.015,mat=3);s.cone(c,v(1.30,.75,0),.006,.006,mat=3)
    s.box(v(.36,.30,0),v(.94,.025,.028),.01);s.box(v(-.01,.362,0),v(.12,.022,.14),.02,mat=3);X=nz(v(.55,.83,0));Y=nz(v(-.83,.55,0))
    for q in(-1,1):s.box(v(.74,.285,q*.09)+X*.055-Y*.090,v(.15,.010,.055),.006,X=X,Y=Y,mat=3)
    cyl(s,(1.30,.50,0),(0,0,1),.075,.25);s.box(v(1.27,.13,0),v(.03,.13,.03),mat=3);s.box(v(1.27,.02,0),v(.05,.02,.28));s.box(v(-.52,.15,0),v(.02,.15,.02),mat=3);s.box(v(-.52,.018,0),v(.04,.018,.18));return a,{('quad',''):1,('glute',''):1,('rhom',''):2}
NA=dict(copenhagen_short=(cops,(.12,.42,0,.96,-28,20),Dw((-.02,.05,.15),(-.02,.24,.15)),1),copenhagen_long=(copl,(.20,.42,0,1.02,-28,20),NOA,1),ball_leg_curl=(ball,(.24,.42,0,1.04,14,5),Dw((.98,.92,0),(.64,.92,0)),0),
 single_leg_balance=(balance,(.05,1.05,0,1.12,-48,6),NOA,1),skater_bound=(bound,(0,.78,-.1,.95,46,8),Dw((-.20,-.03,.25),(.20,-.03,.25)),0),slider_lateral_push=(slide,(.14,.76,-.1,.90,-14,8),Dw((.24,-.03,.22),(.64,-.03,.22)),0),
 tibialis_raise=(tibr,(.24,.93,0,1.04,44,8),Dw((.70,.05,0),(.68,.32,0),6),0),straight_arm_pulldown=(sapd,(.38,1.14,0,1.20,-6,5),Dw((.76,1.66,0),(.42,.84,0),-26),0),pull_up_negative=(pun,(0,1.32,0,1.38,18,3),Dw((.52,1.90,0),(.52,1.40,0)),0),
 cardio_4x4=(rower,(.47,.62,0,1.10,-14,9),Dw((-.22,.68,0),(-.56,.68,0)),1))
mn=lambda X,m,i=1:round(X[m,i].min()*100,1)
CK=dict(tibialis_raise=lambda X,J,r:('wall at 0: pelvis',mn(X,TRK&(X[:,1]<1.1),0),'upper back',mn(X,TRK&(X[:,1]>1.2),0),'heads',mn(X,HEAD,0)),
 ball_leg_curl=lambda X,J,r:('shoulders floor',mn(X,TRK),'head floor',mn(X,HEAD),'line sh-hip-knee',round(ang((J['sL']+J['sR'])/2,J['hip'],(J['kL']+J['kR'])/2)),'ankle y',J['aL'][1].round(3)),
 copenhagen_short=lambda X,J,r:('line',round(ang((J['sL']+J['sR'])/2,J['hL'],J['kL'])),'knee y',J['kL'].round(3)),copenhagen_long=lambda X,J,r:('line',round(ang((J['sL']+J['sR'])/2,J['hL'],J['aL'])),'ankle',J['aL'].round(3)),
 slider_lateral_push=lambda X,J,r:('head heights',[r[e][1]['head'][1].round(3) for e in(0,1)]),cardio_4x4=lambda X,J,r:('seat .384, body',mn(X,TRK)))
if __name__=='__main__':run(NA,sys.argv[1:] or list(NA),chk=CK)
