"""Batch 2: poses from picture-review.md (skating chat's briefs)."""
from colours import *
Z3=(0,0,1);D=(0,-1,0)
def cop2(e):
    s=S();up=nz(v(-.995,.10,0));hip=v(0,.46,0);lf=np.cross(up,v(*Z3));sh=hip+up*.465-lf*.182;f=nz(v(.45,0,.9));wr=v(sh[0],sh[1]-.289,0)+f*.26
    J=person(s,hip,up,v(*Z3),{'L':((.545,.50,-.40),(.6,0,.8),(.25,0,-1)),'R':((.80,.21,.05),(0,.2,1),(.25,-.1,1))},{'R':(tuple(wr),D,tuple(f),D,.05),'L':((-.06,.70,.09),(-.2,1,-.2),(.7,-.5,.15),(0,-1,-.3),.15)},{('add','L'):1,('obl','R'):2},look=v(-1,.1,0))
    s.box(v(.47,.425,-.27),v(.14,.035,.40),.025)
    for z in(-.56,-.13):s.box(v(.47,.20,z),v(.022,.20,.022),mat=3);s.box(v(.47,.018,z),v(.15,.018,.022),mat=3)
    return s,J
def ball2(e):
    s=S();r=.275;sx=-.36;sy=.10
    if e:a=math.radians(47);an=(.655,.625);bc=.71;ft=(1,-.05,0);pl=(-.6,1,0)
    else:a=math.radians(23);an=(.865,.60);bc=.92;ft=(-.35,1,0);pl=(0,1,0)
    up=v(-math.cos(a),-math.sin(a),0);hip=v(sx,sy,0)-up*.465;fw=v(up[1],-up[0],0)
    J=person(s,hip,up,fw,{k:((an[0],an[1],z),pl,ft) for k,z in(('L',-.09),('R',.09))},{'L':((sx+.34,.036,-.40),(0,0,-1),(1,0,-.3),D,.03),'R':((sx+.34,.036,.40),(0,0,1),(1,0,.3),D,.03)},{('ham',''):1,('glute',''):2} if e else {},look=v(-1,.03,0),headc=(sx-.245,.10,0))
    s.cone(v(bc,r,0),v(bc,r,.001),r,r,mat=4);return s,J
def bal(e):
    s=S();h=v(.06,1.13,-.03)
    J=person(s,h,v(-.03,1,.05),v(*Z3),{'R':((0,.30,.0),(0,0,1),(0,0,1)),'L':((.17,.58,-.30),(0,0,1),(0,-.75,.6))},{'R':((-.44,1.27,.10),(-.2,-.5,-1),(-.8,-.45,.3),D,.12),'L':((.56,1.27,.10),(.2,-.5,-1),(.8,-.45,.3),D,.12)},{('calf','R'):1,('tib','R'):1,('gmed','R'):2})
    s.ell(v(0,.045,.03),(.30,.185,.30),v(1,0,0),v(0,1,0),mat=4,k=0);cyl(s,(0,.028,.03),(0,1,0),.022,.325,3);return s,J
def bound(e):
    s=S();q=1 if e else -1;K='LR' if e else 'RL';h=v(q*.16,.69,-.25);m=lambda x,y,z:(q*x,y,z)
    J=person(s,h,v(q*.02,.84,.54),v(0,-.5,.85),{K[0]:(m(.25,.085,0),(q*.05,0,1),(q*.1,0,1)),K[1]:(m(-.14,.27,-.55),(0,-.2,1),(0,-.8,-.5))},{K[1]:(m(.12,.80,.26),(-q*.6,-1,0),(q*.8,.1,.5),(0,-.5,-1),.15),K[0]:(m(.60,.88,-.22),(q*.5,-.3,-1),(q*.6,-.5,-.5),(0,-.6,1),.15)},{('glute',K[0]):1,('gmed',K[0]):1,} if e else {},look=v(0,.95,.3));return s,J
def slide(e):
    s=S();h=v(-.02,.665,-.25);ax=.63 if e else .09
    J=person(s,h,v(0,.84,.54),v(0,-.5,.85),{'R':((-.10,.085,0),(-.05,0,1),(-.05,0,1)),'L':((ax,.108,-.02),(.1,.15,1),(.12,0,1))},{'R':((-.07,.86,.27),(-1,-1,0),(.5,.5,.6),(1,0,0),.35),'L':((.03,.85,.27),(1,-1,0),(-.5,.5,.6),(-1,0,0),.35)},{('glute','R'):1,('quad','R'):1,('add','L'):2} if e else {},look=v(0,.95,.3))
    cyl(s,(ax+.005,.012,.04),(0,1,0),.012,.14);return s,J
def lowwalk2(e):
    s=S();up=nz(v(.80,.60,0));fw=v(.60,-.80,0);h=v(-.16,.705,0);b=h+up*.13-fw*.115
    J=person(s,h,up,fw,{'R':((.12,.085,.09),(1,0,0),(1,0,0)),'L':((-.74,.175,-.09),(1,-.2,0),(.70,-.71,0))},{'R':(tuple(b+v(0,0,.09)),(-.5,1,.6),(-.35,-.1,-.9),(-.6,.8,0),.35),'L':(tuple(b+v(.02,.02,-.09)),(-.5,1,-.6),(-.35,-.1,.9),(-.6,.8,0),.35)},{('quad','R'):1,('glute','R'):2},look=v(.45,.89,0));return s,J
def tibr(e):
    s=S();ft=(.80,.60,0) if e else(1,0,0);ay=.095;h=v(.125,.9255,0)
    J=person(s,h,v(-.045,1,0),v(1,0,0),{'R':((.345,ay,.09),(1,0,0),ft),'L':((.345,ay,-.09),(1,0,0),ft)},{'R':((.10,.86,.25),(-1,0,.3),D,(-1,0,0),.1),'L':((.10,.86,-.25),(-1,0,-.3),D,(-1,0,0),.1)},{('tib',''):1} if e else {})
    s.box(v(-.035,1.0,-.12),v(.035,1.0,.42));return s,J
def sapd(e):
    s=S();up=nz(v(.5,.866,0));h=v(-.12,.905,0);sh=h+up*.465;a=math.radians(-97 if e else 50);u=v(math.cos(a),math.sin(a),0);wm=sh+u*.528;pul=v(.80,1.98,0)
    arms={k:(tuple(wm+v(0,0,q*.12)),(-u[1]*(1)*(1),u[0],q*.8) if 0 else (-.5,-.4,q*.9),tuple(u+v(.12,0,0)),(0,0,-q),.95) for k,q in(('L',-1),('R',1))}
    J=person(s,h,up,v(.866,-.5,0),{'R':((0,.085,.10),(1,0,0),(1,0,0)),'L':((0,.085,-.10),(1,0,0),(1,0,0))},arms,{('lat',''):1,('tri',''):2} if e else {},look=v(.42,.9,0))
    hc=[wm+nz(u+v(.12,0,0))*.088+v(0,0,q*.092) for q in(-1,1)];m=(hc[0]+hc[1])/2;k=m+nz(pul-m)*.16
    for c in hc:s.cone(k,c-nz(k-c)*.05,.013,.013,mat=3);
    for c in hc:s.cone(c-nz(k-c)*.05,c-nz(k-c)*.075,.022,.022,mat=3)
    s.cone(k,pul,.006,.006,mat=3);cyl(s,pul+v(.04,.0,0),(0,0,1),.02,.05);s.box(v(.93,1.08,0),v(.04,1.08,.04));s.box(v(.88,2.08,0),v(.09,.03,.03));s.box(v(.93,.02,0),v(.18,.02,.24));return s,J
def pun(e):
    s=S();by=2.16;hy=1.065 if e else 1.60;zb=.03 if e else .10
    arms={k:(GR((q*.27,by,0),(0,1,0),(0,0,-1)),(q*.6,-1,.15 if e else -.1),(0,1,0),(0,0,-1),1) for k,q in(('L',-1),('R',1))}
    J=person(s,v(0,hy,zb),v(0,1,.02),v(0,0,-1),{'R':((.07,hy-.85,zb+.03),(0,0,-1),(0,-.75,-.65)),'L':((-.07,hy-.85,zb+.03),(0,0,-1),(0,-.75,-.65))},arms,{('lat',''):1,('bi',''):2} if e else {})
    s.cone(v(-.66,by,0),v(.66,by,0),.0155,.0155,mat=3)
    for q in(-1,1):s.box(v(q*.68,1.09,0),v(.03,1.09,.03));s.box(v(q*.68,.02,0),v(.04,.02,.25))
    return s,J
def row(e):
    s=S();up=nz(v(.26,.966,0));h=v(0,.475,0);sh=h+up*.465;w=v(sh[0]+.525,.80,0);hd=nz(v(1,-.05,0));pn=v(-.05,-1,0)
    J=person(s,h,up,v(.966,-.26,0),{k:((.63,.265,q*.09),(0,1,0),(.55,.83,0)) for k,q in(('L',-1),('R',1))},{k:((w[0],w[1],q*.13),(-.1,-1,q*.5),tuple(hd),tuple(pn),1) for k,q in(('L',-1),('R',1))},{('quad',''):1,('glute',''):1,('rhom',''):2},look=v(.12,.99,0))
    c=v(w[0],w[1],0)+hd*.088+pn*.028;s.cone(c-v(0,0,.24),c+v(0,0,.24),.015,.015,mat=3);s.cone(c,v(1.20,.735,0),.006,.006,mat=3)
    s.box(v(.30,.30,0),v(.88,.025,.028),.01);s.box(v(-.01,.362,0),v(.12,.022,.14),.02,mat=3)
    X=nz(v(.55,.83,0));Y=nz(v(-.83,.55,0))
    for q in(-1,1):s.box(v(.72,.285,q*.09),v(.15,.010,.055),.006,X=X,Y=Y,mat=3)
    cyl(s,(1.20,.50,0),(0,0,1),.075,.25);s.box(v(1.17,.13,0),v(.03,.13,.03),mat=3);s.box(v(1.17,.02,0),v(.05,.02,.28));s.box(v(-.52,.15,0),v(.02,.15,.02),mat=3);s.box(v(-.52,.018,0),v(.04,.018,.18));return s,J
B2=dict(copenhagen_short=(cop2,(.10,.42,0,.92,-28,20)),ball_leg_curl=(ball2,(.27,.40,0,1.02,14,5)),single_leg_balance=(bal,(.05,1.0,0,1.06,-48,6)),skater_bound=(bound,(0,.72,-.1,.85,24,8)),slider_lateral_push=(slide,(.14,.70,-.1,.82,-14,8)),
 low_walk=(lowwalk2,(-.08,.68,0,.86,-12,5)),tibialis_raise=(tibr,(.30,.90,0,1.0,16,6)),straight_arm_pulldown=(sapd,(.38,1.06,0,1.13,-6,5)),pull_up_negative=(pun,(0,1.24,0,1.28,18,3)),cardio_4x4=(row,(.44,.58,0,1.04,-14,9)))
P.update(B2);HOLD|={'copenhagen_short','single_leg_balance','low_walk','cardio_4x4'}
def Aw(cam,a,b,bow=0,d=False):return A(cam,a,b,bow,8,d)
AR.update(copenhagen_short=lambda c,n:Aw(c,(-.02,.05,.15),(-.02,.26,.15)),ball_leg_curl=lambda c,n:Aw(c,(1.0,.88,0),(.66,.88,0)),single_leg_balance=lambda c,n:'',
 skater_bound=lambda c,n:Aw(c,(-.20,-.03,.25),(.20,-.03,.25)),slider_lateral_push=lambda c,n:Aw(c,(.24,-.03,.22),(.62,-.03,.22)),low_walk=lambda c,n:Aw(c,(-.74,.74,0),(-.38,.74,0)),
 tibialis_raise=lambda c,n:Aw(c,(.66,.05,0),(.64,.30,0),6),straight_arm_pulldown=lambda c,n:Aw(c,(.66,1.62,0),(.36,.80,0),-26),pull_up_negative=lambda c,n:Aw(c,(.45,1.80,0),(.45,1.30,0)),cardio_4x4=lambda c,n:Aw(c,(-.20,.62,0),(-.54,.62,0)))
if __name__=='__main__':
    from overview import sheet
    ns=[a for a in sys.argv[1:] if a!='-p'] or list(B2)
    if '-p' in sys.argv:NR[0]=520
    for n in ns:rend(n);rgba(n,'alpha').save(f'out/C1_{n}.png')
    sheet(list(B2),'sheet2.png',4,400)
