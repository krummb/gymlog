"""Batch 5: home mobility (skating chat's briefs)."""
from batch4 import *
def sup(sx,sy=.10):return dict(headc=(sx-.245,sy+.002,0),look=v(-1,.03,0))
def catcow(e):
    s=S();B=40 if e else -20;c=math.radians(13+B/2);up=v(math.cos(c),math.sin(c),0);fw=v(up[1],-up[0],0)
    J=person(s,v(0,.487,0),up,fw,{k:((-.415,.052,q*.09),(1,-.6,0),(-1,-.05,0)) for k,q in(('L',-1),('R',1))},{k:((.445,.045,q*.18),(-1,0,q*.3),(1,-.02,0),D,0) for k,q in(('L',-1),('R',1))},{('erec',''):1} if e else {},look=v(.74,-.67,0) if e else v(.93,.36,0),bend=B);return s,J
def deadbug(e):
    s=S();sx=-.465;up=v(-1,0,0);fw=v(0,1,0);st=lambda q:((.425,.545,q*.09),(-.2,1,0),(.05,1,0))
    J=person(s,v(0,.102,0),up,fw,{'R':st(1),'L':((.835,.245,-.09),(0,1,0),(.25,1,0)) if e else st(-1)},{'R':((sx-.505,.27,.17),(0,1,.3),(-1,.10,0),(0,0,-1),.1) if e else ((sx,.640,.17),(.3,0,1),(0,1,0),(0,0,-1),.1),'L':((sx,.640,-.17),(.3,0,-1),(0,1,0),(0,0,1),.1)},{('abs',''):1} if e else {},**sup(sx));return s,J
def bridge(e):
    s=S();sx=-.42;sy=.098;a=math.radians(27);up=v(-math.cos(a),-math.sin(a),0);h=v(sx,sy,0)-up*.465
    J=person(s,h,up,v(up[1],-up[0],0),{k:((h[0]+.40,.085,q*.10),(0,1,0),(1,0,0)) for k,q in(('L',-1),('R',1))},{k:((sx+.40,.036,q*.33),(0,0,q),(1,0,q*.1),D,.03) for k,q in(('L',-1),('R',1))},{('glute',''):1},**sup(sx));return s,J
def fig4(e):
    s=S();sx=-.465
    J=person(s,v(0,.105,0),v(-1,0,0),v(0,1,0),{'L':((.275,.565,-.09),(-.6,1,0),(.12,1,0)),'R':((-.195,.475,-.10),(.25,.45,1),(-.15,1,-.1))},{'R':((-.015,.335,-.005),(.2,-.3,1),(.1,.15,-1),(-1,.2,0),.45),'L':((-.015,.335,-.185),(.2,-.3,-1),(.1,.15,1),(-1,.2,0),.45)},{('glute','R'):1,('gmed','R'):1},**sup(sx));return s,J
def suph(e):
    s=S();sx=-.465;a=math.radians(60);d=v(math.cos(a),math.sin(a),0);h=v(0,.103,.09);an=h+d*.852;ft=v(-d[1],d[0],0);wr=v(-.20,.50,0)
    J=person(s,v(0,.103,0),v(-1,0,0),v(0,1,0),{'R':(tuple(an),(-1,.6,0),tuple(ft)),'L':((.853,.075,-.09),(0,1,0),(.1,1,0))},{k:((wr[0],wr[1],.03+q*.055),(.2,-.6,q),(.72,.62,0),(-.62,.72,0),1) for k,q in(('L',-1),('R',1))},{('ham','R'):1},**sup(sx))
    b=an+d*.088+ft*.095
    for q in(-1,1):
        w=v(wr[0],wr[1],.03+q*.055)+nz(v(.72,.62,0))*.088+nz(v(-.62,.72,0))*.028;e_=b+v(0,0,q*.036)-d*.03;s.cone(w,e_,.010,.010,mat=3);s.cone(w,w-nz(v(.72,.62,0))*.0-v(.03,.10,0),.010,.010,mat=3)
        s.cone(e_,b+v(0,0,q*.018)+d*.004,.012,.012,mat=3)
    s.cone(b+v(0,0,-.018)+d*.004,b+v(0,0,.018)+d*.004,.012,.012,mat=3);return s,J
def calfs(e):
    s=S();wx=.44;a=math.radians(28);d=v(math.sin(a),math.cos(a),0);an=v(-.62,.085,.09);h=an+d*.8585-v(0,0,.09)
    J=person(s,h,d,v(d[1],-d[0],0),{'R':(tuple(an),(1,0,0),(1,0,0)),'L':((.05,.085,-.09),(1,.1,0),(1,0,0))},{k:((wx-.035,1.27,q*.17),(-.2,-1,q*.4),(0,1,0),(1,0,0),0) for k,q in(('L',-1),('R',1))},{('calf','R'):1})
    s.box(v(wx+.035,.88,-.10),v(.035,.88,.42));return s,J
def child(e):
    s=S();h=v(-.355,.285,0);c=math.radians(4);up=v(math.cos(c),math.sin(c),0)
    J=person(s,h,up,v(up[1],-up[0],0),{k:((-.425,.055,q*.085),(1,-.45,q*.35),(-1,-.05,0)) for k,q in(('L',-1),('R',1))},{k:((.575,.040,q*.19),(-.2,.6,q),(1,-.02,0),D,.02) for k,q in(('L',-1),('R',1))},{('erec',''):1},look=v(.97,-.20,0),headc=(.305,.100,0),bend=35);return s,J
def hipf(e):
    s=S();up=nz(v(-.174,.985,0));fw=v(.985,.174,0);h=v(.113,.472,0)
    J=person(s,h,up,fw,{'R':((-.42,.055,.09),(.6,-1,0),(-1,-.05,0)),'L':((.535,.085,-.09),(1,1,0),(1,0,0))},{k:((.385,.625,q*.05-.07),(-.6,-.8,q*.7),(1,-.10,0),D,.12) for k,q in(('L',-1),('R',1))},{('hipf','R'):1},look=v(0,1,0),bend=10);return s,J
def thor(e):
    s=S();up=nz(v(-.982,.19,0));h=v(0,.152,0);fw=v(*Z3)
    J=person(s,h,up,fw,{'R':((.42,.050,.43),(-1,0,1),(.05,0,1)),'L':((.42,.150,.43),(-1,0,1),(.05,0,1))},{'R':((-.46,.045,.545),(1,0,.3),(0,0,1),(0,1,0),.05),'L':((-.52,.585,-.585),(0,-.5,-.5),(-.1,.40,-.90),(0,.90,.40),.08) if e else ((-.46,.115,.435),(.3,1,.2),(0,-.12,1),D,.05)},{('pec','L'):1} if e else {},look=v(-1,.05,0),headc=(-.715,.262,-.02 if e else .02),twist=50 if e else 0)
    s.box(v(-.75,.082,-.02),v(.13,.078,.21),.06);return s,J
B5=dict(cat_cow=(catcow,(.06,.50,0,.84,-14,14)),dead_bug=(deadbug,(-.06,.42,0,1.14,10,24)),glute_bridge_hold=(bridge,(-.06,.34,0,.82,14,5)),figure4_stretch=(fig4,(-.14,.38,.05,.76,38,22)),supine_hamstring=(suph,(.07,.55,0,1.04,-14,9)),
 calf_stretch=(calfs,(-.12,.80,0,.95,-14,5)),childs_pose=(child,(.03,.26,0,.80,-14,14)),hip_flexor_stretch=(hipf,(.06,.68,0,.82,24,6)),thoracic_rotation=(thor,(-.18,.26,-.10,.94,14,44)))
P.update(B5);HOLD|={'glute_bridge_hold','figure4_stretch','supine_hamstring','calf_stretch','childs_pose','hip_flexor_stretch'};OVER|={'thoracic_rotation','cat_cow'}
AR.update(cat_cow=lambda c,n:Aw(c,(.23,.84,0),(.23,1.10,0),0,True),dead_bug=lambda c,n:Aw(c,(1.0,.66,-.1),(1.0,.36,-.1))+Aw(c,(-.76,.80,.17),(-1.04,.50,.17),-16),glute_bridge_hold=lambda c,n:Aw(c,(0,.52,0),(0,.76,0)),
 figure4_stretch=lambda c,n:Aw(c,(.10,.78,-.09),(-.22,.80,-.09)),supine_hamstring=lambda c,n:Aw(c,(.44,1.18,.09),(.12,1.20,.09),-8),calf_stretch=lambda c,n:Aw(c,(-.68,.90,0),(-.38,.90,0)),childs_pose=lambda c,n:Aw(c,(-.28,.55,0),(-.62,.52,0)),
 hip_flexor_stretch=lambda c,n:Aw(c,(-.26,.52,.1),(-.05,.52,.1)),thoracic_rotation=lambda c,n:Aw(c,(-.22,.25,.42),(-.30,.66,-.50),-34))
TW=['goblet_squat','reverse_fly','hanging_knee_raise']
if __name__=='__main__':
    from overview import sheet
    ns=[a for a in sys.argv[1:] if a!='-p'] or list(B5)+TW
    if '-p' in sys.argv:NR[0]=520
    for n in ns:rend(n);rgba(n,'alpha').save(f'out/C1_{n}.png')
    sheet(list(B5)+TW,'sheet5.png',4,440)
