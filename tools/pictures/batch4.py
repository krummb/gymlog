"""Batch 4: the rest of the skating program (replaces the first GPT set)."""
from batch3 import *
U=(0,1,0)
def benchx(s,x0,x1,top,hz=.145,legs=True):
    s.box(v((x0+x1)/2,top-.04,0),v((x1-x0)/2,.04,hz),.025)
    if legs:
        for x in(x0+.10,x1-.10):s.box(v(x,(top-.08)/2,0),v(.03,(top-.08)/2,.03),mat=3);s.box(v(x,.02,0),v(.03,.02,.2),mat=3)
def stack(s,x,y,z=0,h=2.0):
    s.box(v(x+.09,h/2,z),v(.04,h/2,.04));s.box(v(x+.09,.02,z),v(.18,.02,.24));cyl(s,(x+.02,y,z),(0,0,1),.02,.05)
def cab(s,a,b):s.cone(v(*a),v(*b),.006,.006,mat=3)
def pallof(e):
    s=S();z=.47 if e else .17;y=1.27
    J=person(s,v(0,.94,0),U_(),v(*Z3),{'R':((-.17,.085,0),(-.1,0,1),(-.15,0,1)),'L':((.17,.085,0),(.1,0,1),(.15,0,1))},{k:((q*.035,y,z),(q*1,-.7,-.2),(0,0,1),(-q,0,0),.8) for k,q in(('L',1),('R',-1))},{('obl',''):1,('abs',''):1} if e else {})
    h=v(0,y,z+.095);s.cone(h-v(0,.06,0),h+v(0,.06,0),.014,.014,mat=3);cab(s,h,(.95,1.27,.20));s.box(v(1.03,1.0,.20),v(.04,1.0,.04));s.box(v(1.03,.02,.20),v(.18,.02,.24));cyl(s,(.97,1.27,.20),(0,0,1),.02,.05);return s,J
def U_():return v(0,1,0)
def dbb(e):
    s=S();arms={}
    for k,q in(('L',-1),('R',1)):
        c=v(-.45,1.115,q*.20) if e else v(-.36,.70,q*.36);arms[k]=(GR(c,(0,1,0),(1,0,0)),(.45,-1,q*.75),(0,1,0),(1,0,0),1);dumb(s,c,(0,0,1),.045,.05)
    J=person(s,v(0,.535,0),v(-1,0,0),v(0,1,0),{'L':((.40,.085,-.22),(1,1,0),(1,0,-.25)),'R':((.40,.085,.22),(1,1,0),(1,0,.25))},arms,{('pec',''):1,('tri',''):2} if e else {})
    benchx(s,-.88,.22,.445);return s,J
def pup(e):return pun(not e) if 0 else _pup(e)
def _pup(e):
    s=S();by=2.16;hy=1.60 if e else 1.065;zb=.10 if e else .03
    arms={k:(GR((q*.27,by,0),(0,1,0),(0,0,-1)),(q*.6,-1,-.1 if e else .15),(0,1,0),(0,0,-1),1) for k,q in(('L',-1),('R',1))}
    J=person(s,v(0,hy,zb),v(0,1,.02),v(0,0,-1),{'R':((.07,hy-.85,zb+.03),(0,0,-1),(0,-.75,-.65)),'L':((-.07,hy-.85,zb+.03),(0,0,-1),(0,-.75,-.65))},arms,{('lat',''):1,('bi',''):2} if e else {})
    s.cone(v(-.66,by,0),v(.66,by,0),.0155,.0155,mat=3)
    for q in(-1,1):s.box(v(q*.68,1.09,0),v(.03,1.09,.03));s.box(v(q*.68,.02,0),v(.04,.02,.25))
    return s,J
def oar(e):
    s=S();h=v(-.10,.925,0);up=nz(v(.975,.22,0));fw=v(up[1],-up[0],0);sh=h+up*.465;c=v(.12,.70,.225) if e else v(sh[0]+.01,.415,.21)
    J=person(s,h,up,fw,{'L':((-.505,.505,-.09),(.7,-.7,0),(-1,-.12,0)),'R':((-.06,.085,.21),(1,0,.1),(1,0,.1))},{'L':((sh[0]+.04,.492,-.15),(-.3,0,-1),(1,-.08,0),D,.0),'R':(GR(c,D,(0,0,-1)),(-1,.7,.25),D,(0,0,-1),1)},{('lat','R'):1,('bi','R'):2} if e else {},look=v(.93,.36,0))
    dumb(s,c,(1,0,0),.05,.05);s.box(v(.02,.41,-.13),v(.62,.04,.14),.025)
    for x in(-.48,.52):s.box(v(x,.19,-.13),v(.03,.19,.03),mat=3);s.box(v(x,.02,-.13),v(.03,.02,.2),mat=3)
    return s,J
def shp_(e):
    s=S();arms={}
    for k,q in(('L',1),('R',-1)):
        c=v(q*.20,1.595,.01) if e else v(q*.315,1.225,.03);arms[k]=(GR(c,(0,1,0),(0,0,1)),(q*1,-1,.15),(0,1,0),(0,0,1),1);dumb(s,c,(1,0,0),.045,.05)
    J=person(s,v(0,.535,.02),U_(),v(*Z3),{'L':((.22,.085,.42),(.15,1,.3),(.2,0,1)),'R':((-.22,.085,.42),(-.15,1,.3),(-.2,0,1))},arms,{('delt',''):1,('tri',''):2} if e else {})
    s.box(v(0,.415,.10),v(.16,.035,.20),.025);s.box(v(0,.80,-.13),v(.15,.34,.03),.025);s.box(v(0,.20,.05),v(.03,.19,.03),mat=3);s.box(v(0,.02,.05),v(.05,.02,.28),mat=3);s.box(v(0,.02,-.20),v(.22,.02,.03),mat=3);return s,J
def fpull(e):
    s=S();arms={}
    for k,q in(('L',-1),('R',1)):
        arms[k]=((.115,1.60,q*.225),(-.35,.10,q),(.05,.85,q*.30),(.15,.05,-q),1) if e else ((.515,1.475,q*.055),(-.2,-1,q*.5),(1,.05,0),(0,0,-q),1)
    J=person(s,v(0,.94,0),v(-.03,1,0),v(1,0,0),{'R':((0,.085,.11),(1,0,0),(1,0,0)),'L':((0,.085,-.11),(1,0,0),(1,0,0))},arms,{('rdelt',''):1,('rhom',''):2} if e else {})
    kn=v(.42,1.56,0) if e else v(.80,1.49,0)
    for k,q in(('L',-1),('R',1)):
        a=arms[k];h=v(*a[0])+nz(v(*a[2]))*.075+nz(v(*a[3]))*.03;s.cone(kn,h,.012,.012,mat=3);s.cone(h,h-nz(kn-h)*.05,.02,.02,mat=3)
    cab(s,kn,(1.18,1.50,0));stack(s,1.18,1.50);return s,J
def bdog(e):
    s=S();h=v(0,.495,0);up=nz(v(.982,.19,0));fw=v(up[1],-up[0],0);sh=h+up*.465
    J=person(s,h,up,fw,{'R':((-.415,.052,.09),(1,-.6,0),(-1,-.05,0)),'L':((-.853,.525,-.09),(0,-1,0),(-.25,-1,0)) if e else ((-.415,.052,-.09),(1,-.6,0),(-1,-.05,0))},{'L':((sh[0],.045,-.18),(-1,0,-.3),(1,-.02,0),D,0),'R':((sh[0]+.53,.62,.17),(0,-1,.2),(1,.05,0),(0,0,-1),.05) if e else ((sh[0],.045,.18),(-1,0,.3),(1,-.02,0),D,0)},{('glute','L'):1,('erec',''):2} if e else {},look=v(.985,.05,0));return s,J
def plates(s,c,z=.66,r=.19):
    s.cone(c-v(0,0,z+.17),c+v(0,0,z+.17),.014,.014,mat=3)
    for q in(-1,1):cyl(s,c+v(0,0,q*z),(0,0,1),.022,r)
def dl(e):
    s=S();b=v(.055,.215,0) if e else v(.115,.785,0)
    if e:sh=v(.115,.845,0);up=nz(v(.80,.60,0));h=sh-up*.465
    else:h=v(-.01,.94,0);up=v(.0,1,0)
    arms={k:(GR(b+v(0,0,q*.25),D,(-1,0,0)),(-.6,0,q),D,(-1,0,0),1) for k,q in(('L',-1),('R',1))}
    J=person(s,h,up,v(up[1],-up[0],0),{'R':((0,.085,.11),(1,0,.05),(1,0,.1)),'L':((0,.085,-.11),(1,0,-.05),(1,0,-.1))},arms,{('glute',''):1,('ham',''):1,('erec',''):2} if e else {},look=v(.45,.89,0) if e else None)
    plates(s,b,.68,.19);return s,J
def bulg(e):
    s=S();h=v(-.09,.565,0) if e else v(-.05,.895,0);up=nz(v(.26,.966,0)) if e else nz(v(.12,.99,0));sh=h+up*.465;arms={}
    for k,q in(('L',-1),('R',1)):
        c=v(sh[0]+.01,sh[1]-.622,q*.255);arms[k]=(GR(c,D,(0,0,-q)),(-1,0,q*.3),D,(0,0,-q),1);dumb(s,c,(1,0,0),.045,.045)
    J=person(s,h,up,v(up[1],-up[0],0),{'R':((.215,.085,.09),(1,0,0),(1,0,0)),'L':((-.765,.495,-.09),(.3,-1,0),(-1,-.12,0))},arms,{('quad','R'):1,('glute','R'):1} if e else {},look=v(.10,1,0))
    s.box(v(-.86,.40,-.09),v(.15,.04,.30),.025);s.box(v(-.86,.18,-.09),v(.03,.18,.03),mat=3);s.box(v(-.86,.02,-.09),v(.15,.02,.2),mat=3);return s,J
def calf(e):
    s=S();h=v(0,.535,0);an=(.44,.235) if e else (.40,.130);ft=(.78,-.62,0) if e else (.93,.37,0)
    legs={k:((an[0],an[1],q*.11),(1,1,0),ft) for k,q in(('L',-1),('R',1))};kn,_=ik(h,v(*an,0),.435,.425,v(1,1,0));pd=kn+v(-.075,.093,0)
    J=person(s,h,U_(),v(1,0,0),legs,{k:((pd[0]-.10,pd[1]+.055,q*.14),(-.6,-1,q*.5),(1,-.25,0),D,.35) for k,q in(('L',-1),('R',1))},{('calf',''):1} if e else {})
    s.cone(pd-v(0,0,.22),pd+v(0,0,.22),.042,.042,mat=3);pv=v(1.02,.46,0);w=v(.80,pd[1]+.06,0)
    s.cone(pd+v(.03,.03,0),w,.022,.022,mat=2);s.cone(w,pv,.022,.022,mat=2);s.cone(w-v(0,0,.26),w+v(0,0,.26),.014,.014,mat=3)
    for q in(-1,1):cyl(s,w+v(0,0,q*.20),(0,0,1),.022,.15)
    s.box(v(-.02,.405,0),v(.19,.035,.17),.025);s.box(v(-.02,.20,0),v(.03,.19,.03),mat=3);s.box(v(.53,.043,0),v(.055,.043,.24),.01);s.box(v(.40,.018,0),v(.68,.018,.035),mat=3);s.box(v(1.02,.24,0),v(.03,.22,.03));s.box(v(-.25,.018,0),v(.03,.018,.25),mat=3);s.box(v(1.05,.018,0),v(.03,.018,.25),mat=3);return s,J
def hthr(e):
    s=S();sh=v(-.465,.485,0);h=v(0,.485,0) if e else v(-.065,.247,0);up=nz(sh-h);fw=v(up[1],-up[0],0);b=h+fw*.135+up*.02
    J=person(s,h,up,fw,{k:((.425,.085,q*.12),(.4,1,0),(1,0,q*.1)) for k,q in(('L',-1),('R',1))},{k:(tuple(b+v(-.085,.028,q*.32)),(-.5,-.2,q),(1,-.12,0),D,.8) for k,q in(('L',-1),('R',1))},{('glute',''):1} if e else {},look=v(-.86,.50,0))
    s.cone(b-v(0,0,.17),b+v(0,0,.17),.042,.042,mat=3);plates(s,b,.66,.17)
    s.box(v(-.47,.355,0),v(.14,.04,.42),.025)
    for q in(-1,1):s.box(v(-.47,.16,q*.32),v(.03,.16,.03),mat=3);s.box(v(-.47,.02,q*.32),v(.16,.02,.03),mat=3)
    return s,J
def bext(e):
    s=S();L=nz(v(.66,.75,0));F_=v(L[1],-L[0],0);an=v(-.46,.30,0);h=an+L*.853;up=L if e else nz(v(.90,-.44,0));fw=v(up[1],-up[0],0) if e else v(-.44,-.90,0);c=h+up*.36+fw*.115
    J=person(s,h,up,fw,{k:(tuple(an+v(0,0,q*.09)),tuple(F_),tuple(F_)) for k,q in(('L',-1),('R',1))},{k:(tuple(c+fw*.03-up*.045+v(0,0,q*.125)),tuple(-up*.8+v(0,0,q)),tuple(up*.5-v(0,0,q*.9)),tuple(-fw),.25) for k,q in(('L',-1),('R',1))},{('erec',''):1} if e else {})
    cyl(s,c,fw,.014,.105,3)
    p=h-L*.13+F_*.115;s.box(p,v(.13,.035,.17),.025,X=L,Y=F_);s.cone(p+F_*.03,v(.42,.05,0),.025,.025,mat=2);s.cone(p-L*.05+F_*.03,v(-.20,.05,0),.025,.025,mat=2)
    s.box(v(-.10,.025,0),v(.62,.025,.035),mat=3)
    for x in(-.70,.50):s.box(v(x,.025,0),v(.03,.025,.26),mat=3)
    f=an-L*.105+F_*.05;s.box(f,v(.14,.012,.17),.008,X=F_,Y=L);s.cone(f,v(-.52,.05,0),.022,.022,mat=2)
    r=an-F_*.078+L*.03;s.cone(r-v(0,0,.18),r+v(0,0,.18),.036,.036,mat=3);return s,J
def srow(e):
    s=S();h=v(0,.445,0);wx,wy,wz=(.135,.665,.075) if e else (.515,.80,.05)
    J=person(s,h,v(-.02,1,0),v(1,0,0),{k:((.785,.36,q*.10),(0,1,0),(.35,.94,0)) for k,q in(('L',-1),('R',1))},{k:((wx,wy,q*wz),(-1,-.35,q*.25),(1,-.03,0),(0,0,-q),1) for k,q in(('L',-1),('R',1))},{('lat',''):1,('rhom',''):1,('bi',''):2} if e else {})
    g=v(wx+.09,wy,0)
    for q in(-1,1):s.cone(g+v(0,-.045,q*wz*.6),g+v(0,.045,q*wz*.6),.012,.012,mat=3);s.cone(g+v(0,.0,q*wz*.6),g+v(.09,0,0),.008,.008,mat=3)
    cab(s,g+v(.09,0,0),(1.38,.60,0));stack(s,1.38,.60,0,1.5)
    s.box(v(.10,.325,0),v(.42,.035,.15),.025)
    for x in(-.24,.42):s.box(v(x,.15,0),v(.03,.14,.03),mat=3)
    X=nz(v(.35,.94,0));s.box(v(.885,.33,0),v(.17,.014,.21),.008,X=X,Y=v(-X[1],X[0],0));s.box(v(.55,.02,0),v(.86,.02,.04),mat=3);return s,J
def incl(e):
    s=S();up=nz(v(-.866,.5,0));fw=v(.5,.866,0);h=v(0,.52,0);sh=h+up*.465;arms={}
    for k,q in(('L',-1),('R',1)):
        c=v(sh[0]-.01,sh[1]+.60,q*.20) if e else v(sh[0]+.13,sh[1]+.225,q*.345);arms[k]=(GR(c,(0,1,0),(1,0,0)),(.35,-1,q*.75),(0,1,0),(1,0,0),1);dumb(s,c,(0,0,1),.045,.05)
    J=person(s,h,up,fw,{'L':((.42,.085,-.22),(1,1,0),(1,0,-.25)),'R':((.42,.085,.22),(1,1,0),(1,0,.25))},arms,{('pec',''):1,('tri',''):2} if e else {},look=v(-.80,.60,0))
    p=h+up*.36-fw*.125;s.box(p,v(.42,.032,.145),.025,X=up,Y=fw);s.box(v(.09,.385,0),v(.17,.035,.145),.025)
    s.cone(p+up*.1,v(-.62,.04,0),.024,.024,mat=2);s.cone(v(.08,.36,0),v(.10,.04,0),.026,.026,mat=2);s.box(v(-.26,.02,0),v(.44,.02,.03),mat=3)
    for x in(-.68,.14):s.box(v(x,.02,0),v(.03,.02,.22),mat=3)
    return s,J
def rfly(e):
    s=S();arms={};h=v(0,.555,0)
    for k,q in(('L',-1),('R',1)):
        w=v(q*.708,1.02,-.095) if e else v(q*.10,1.02,-.53);d=nz(w-v(q*.18,1.02,0));m=nz(np.cross(v(0,1,0),d))*(-q);arms[k]=(tuple(w),(0,0,1) if e else (q,0,0),tuple(d),tuple(m),1)
        g=w+d*.088+m*.028;s.cone(g-v(0,.07,0),g+v(0,.07,0),.014,.014,mat=3);t=v(g[0],1.36,g[2]);s.cone(g+v(0,.07,0),t,.018,.018,mat=2);s.cone(t,v(q*.05,1.40,-.22),.02,.02,mat=2)
    J=person(s,h,U_(),v(0,0,-1),{k:((q*.27,.085,-.36),(q*.4,1,-.3),(q*.3,0,-1)) for k,q in(('L',-1),('R',1))},arms,{('rdelt',''):1,('rhom',''):2} if e else {})
    s.box(v(0,.43,-.02),v(.15,.035,.17),.025);s.box(v(0,.22,-.02),v(.03,.20,.03),mat=3);s.box(v(0,.90,-.145),v(.12,.17,.028),.025);s.box(v(0,.72,-.27),v(.04,.72,.04));s.cone(v(0,.90,-.17),v(0,.90,-.27),.02,.02,mat=3);s.box(v(0,.02,-.12),v(.04,.02,.35),mat=3);s.box(v(0,.02,-.45),v(.28,.02,.04),mat=3);s.box(v(0,.02,.2),v(.2,.02,.03),mat=3);return s,J
def hkr(e):
    s=S();by=2.16;up=nz(v(-.37,.93,0));fw=v(.93,.37,0);h=hip_for((0,1.53,0),up,fw,22) if e else v(0,1.065,0)
    an=(.33,.80) if e else (.02,.215);ft=(.8,-.6,0) if e else (.55,-.83,0)
    J=person(s,h,up if e else U_(),fw if e else v(1,0,0),{k:((an[0],an[1],q*.075),(.6,1,0) if e else (1,0,0),ft) for k,q in(('L',-1),('R',1))},{k:(GR((0,by,q*.22),(0,1,0),(1,0,0)),(-.3,0,q),(0,1,0),(1,0,0),1) for k,q in(('L',-1),('R',1))},{('abs',''):1} if e else {},bend=22 if e else 0)
    s.cone(v(0,by,-.60),v(0,by,.60),.0155,.0155,mat=3)
    for q in(-1,1):s.box(v(0,1.09,q*.62),v(.03,1.09,.03));s.box(v(0,.02,q*.62),v(.25,.02,.04))
    return s,J
def gsq(e):
    s=S();h=v(0,.515,-.27) if e else v(0,.925,-.02);up=nz(v(0,.92,.39)) if e else U_();fw=nz(v(0,-.39,.92)) if e else v(*Z3);c=h+up*.405+fw*.165
    J=person(s,h,up,fw,{k:((q*.20,.085,0),(q*.55,0,1),(q*.38,0,1)) for k,q in(('L',1),('R',-1))},{k:(tuple(c+up*.0+v(q*.085,0,0)-fw*.01),(q*.35,-1,.1),tuple(up*1+v(-q*.25,0,0)+fw*.1),(-q,0,0),.35) for k,q in(('L',1),('R',-1))},{('quad',''):1,('glute',''):2} if e else {},look=v(0,.97,.2))
    t=c+up*.10;s.cone(c-up*.12,t,.014,.014,mat=3);cyl(s,t,up,.032,.062);cyl(s,c-up*.10,up,.032,.062);return s,J
B4=dict(pallof_press=(pallof,(.22,.98,.10,1.06,48,9)),db_bench=(dbb,(-.18,.62,0,.92,-34,16)),pull_up=(_pup,(0,1.24,0,1.28,18,3)),one_arm_row=(oar,(.02,.66,0,.80,-16,18)),db_shoulder_press=(shp_,(0,.88,0,.96,24,6)),face_pull=(fpull,(.40,1.0,0,1.10,-38,9)),
 bird_dog=(bdog,(.13,.42,0,1.18,166,20)),deadlift=(dl,(.02,.84,0,1.02,-34,11)),db_bulgarian=(bulg,(-.24,.80,0,.98,-16,6)),calf_raise=(calf,(.36,.66,0,.82,-16,8)),hip_thrust=(hthr,(-.10,.46,0,.88,20,1)),back_extension=(bext,(.10,.82,0,.95,-26,7)),
 seated_row=(srow,(.52,.62,0,1.02,-24,9)),incline_db_press=(incl,(-.16,.72,0,.92,-32,13)),reverse_fly=(rfly,(0,.84,-.05,.98,22,24)),hanging_knee_raise=(hkr,(.08,1.20,0,1.24,38,3)),goblet_squat=(gsq,(0,.82,-.05,.98,58,9)))
P.update(B4);OVER|={'pallof_press','goblet_squat','reverse_fly','face_pull','seated_row','one_arm_row'}
AR.update(pallof_press=lambda c,n:Aw(c,(0,1.02,.22),(0,1.02,.60),0,True),db_bench=lambda c,n:Aw(c,(-.92,.80,0),(-.92,1.14,0),0),pull_up=lambda c,n:Aw(c,(.47,1.35,0),(.47,1.85,0)),one_arm_row=lambda c,n:Aw(c,(.62,.42,.2),(.42,.72,.2),-10),
 db_shoulder_press=lambda c,n:Aw(c,(.50,1.20,0),(.50,1.55,0)),face_pull=lambda c,n:Aw(c,(.72,1.72,0),(.34,1.74,0)),bird_dog=lambda c,n:Aw(c,(-.66,.74,-.1),(-1.0,.74,-.1)),deadlift=lambda c,n:Aw(c,(.62,.80,0),(.62,.36,0),0,True),
 db_bulgarian=lambda c,n:Aw(c,(.52,.98,0),(.52,.60,0),0,True),calf_raise=lambda c,n:Aw(c,(.22,.06,.12),(.24,.27,.12)),hip_thrust=lambda c,n:Aw(c,(.0,.78,0),(.0,1.02,0)),back_extension=lambda c,n:Aw(c,(.86,.82,0),(.70,1.42,0),14,True),
 seated_row=lambda c,n:Aw(c,(.62,1.0,0),(.26,1.0,0)),incline_db_press=lambda c,n:Aw(c,(-.86,1.02,0),(-.86,1.36,0)),reverse_fly=lambda c,n:Aw(c,(.36,1.12,-.55),(.80,1.12,-.20),-10)+Aw(c,(-.36,1.12,-.55),(-.80,1.12,-.20),10),
 hanging_knee_raise=lambda c,n:Aw(c,(.74,.96,.1),(.72,1.32,.1),0),goblet_squat=lambda c,n:Aw(c,(0,1.10,-.66),(0,.66,-.66),0,True))
FIX=['neck_iso','band_ext_rotation','forearm_rotation','backpack_walk']
if __name__=='__main__':
    from overview import sheet
    ns=[a for a in sys.argv[1:] if a!='-p'] or list(B4)+FIX
    if '-p' in sys.argv:NR[0]=520
    for n in ns:rend(n);rgba(n,'alpha').save(f'out/C1_{n}.png')
    sheet(list(B4)+FIX,'sheet4.png',5,380)
