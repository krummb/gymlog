"""One loop for every cable and free-weight exercise: python3 gl.py name ...  (names 'all1'/'all2' = half the list each)
The still's own code is run with e between 0 and 1: every 'X if e else Y' becomes a mix, so joints turn and the equipment follows the hands."""
from loops import *
import ast,inspect,textwrap,nb2,t5
from ne import bells
def MIX(x,y,e):
    if e>=1:return x
    if e<=0:return y
    if x is None or y is None:return x if e>.5 else y
    if isinstance(x,dict):return x if not x or not y or set(x)!=set(y) else {k:MIX(x[k],y[k],e) for k in x}
    if np.isscalar(x) and np.isscalar(y):return y+(x-y)*e
    if any(not np.isscalar(i) and i is not None for i in x):return tuple(MIX(i,j,e) for i,j in zip(x,y))
    return v(*y)*(1-e)+v(*x)*e
class TR(ast.NodeTransformer):
    def visit_IfExp(self,n):
        self.generic_visit(n);t=n.test;neg=isinstance(t,ast.UnaryOp) and isinstance(t.op,ast.Not);t=t.operand if neg else t
        if isinstance(t,ast.Name) and t.id=='e':
            if isinstance(n.body,ast.Dict) and isinstance(n.orelse,ast.Dict) and not n.orelse.keys:return n.body
            x,y=(n.orelse,n.body) if neg else (n.body,n.orelse);return ast.Call(ast.Name('MIX',ast.Load()),[x,y,ast.Name('e',ast.Load())],[])
        return n
def soft(f,sub=(),**patch):
    """the function f with every e-choice mixed; patch replaces helpers it calls"""
    f=inspect.unwrap(f);src=textwrap.dedent(inspect.getsource(f))
    for a,b in sub:assert src.count(a)==1,(a,src.count(a));src=src.replace(a,b)
    tr=TR().visit(ast.parse(src));tr.body[0].decorator_list=[];ast.fix_missing_locations(tr);g=dict(f.__globals__);g.update(MIX=MIX,**patch);exec(compile(tr,f.__name__,'exec'),g);return g[f.__name__]
SL=lambda a,b,t:nz(nz(v(*a))*(1-t)+nz(v(*b))*t)
def mix(a0,a1,t,arms='ik',leg=False,hiparc=False):
    a=norm(lerp(a0,a1,t))
    for k in('look','soft'):
        if a0.get(k) is None and a1.get(k) is not None and k=='look':a['look']=SL(a0['up'],a1['look'],t)
    if leg:a=arcs(a,a0,a1,t)
    if hiparc:f=lambda x:(v(*x['legs']['L'][0])+v(*x['legs']['R'][0]))/2;d=lambda x:np.linalg.norm(v(*x['hip'])-f(x));w=v(*a['hip'])-f(a);a['hip']=f(a)+nz(w)*(d(a0)*(1-t)+d(a1)*t)
    if arms!='ik':
        J0,J1=Jp(a0),Jp(a1)
        for k in arms:nd.put(a,k,SL(J0['e'+k]-J0['s'+k],J1['e'+k]-J1['s'+k],t),SL(J0['w'+k]-J0['e'+k],J1['w'+k]-J1['e'+k],t))
    return a
cs_=lambda a:(lambda J:{k:J['g'+k] for k in'LR'})(Jp(a))
gm=lambda a:(lambda c:(c['L']+c['R'])/2)(cs_(a))
def mixed(P,ex=None,**kw):
    """pose function with mixed ends; ex(a) gives the second value it returns"""
    e0,e1=P(0),P(1);g=lambda r:dict(r[0] if isinstance(r,tuple) else r)
    def f(e,*_):
        if e in(0,1):return P(int(e))
        a=mix(g(e0),g(e1),e,**kw);return (a,ex(a)) if ex else a
    return f
cl=lambda x:ez(min(1,max(0,x)))
def F_hinge(T,kind,F):
    z,bx0={'bb':(.25,.112),'db':(.165,.128)}[kind]
    def f(e,*_):
        if e in(0,1):return ne.hingep(int(e),T,kind)
        t=math.radians(88.3*(1-e)+T*e);up=v(math.cos(t),math.sin(t),0);x=-.025-.19*e;h=v(x,.076+math.sqrt(legd(172-15*e)**2-x*x),0);bx=bx0+.022*(1-e)
        a=dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((0,.076,q*.115),(1,0,q*.05),(1,0,q*.08)) for k,q in LR},arms={k:((0,0,0),(-.6,0,q),D,(-1,0,0),1) for k,q in LR},look=SL((.03,1,0),(.66,.75,0),e));cs={}
        for _ in range(3):
            for k,q in LR:cs[k]=togrip(a,k,lambda y,q=q:(bx,y,q*z),.83-.38*e,171)
            X=pose(B,fine=True,**a)[0];m=ne.W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('upperleg','lowerleg'))]].sum(1)>.7;bx-=np.hypot(X[m,0]-bx,X[m,1]-cs['R'][1]).min()-(.0145 if kind=='bb' else .045)-.003
        return a,cs
    return soft(F,hingep=lambda e,*_:f(e))
def P_pth(e):
    if e in(0,1):return ne.pthp(int(e))
    t=math.radians(90.6*(1-e)+24*e);up=v(math.cos(t),math.sin(t),0);x=-.27*e;h=v(x,.076+math.sqrt(legd(165-13*e)**2-x*x-.05**2),0);a=mix(ne.pthp(0),ne.pthp(1),e);a.update(hip=h,up=up,fwd=v(up[1],-up[0],0))
    for k,q in LR:aim(a,k,v(.20,-1,-q*.31)*(1-e)+v(-.42,-.90,-q*.30)*e,169)
    return a
OG,OZ=.335,.175
def P_ohp(e):
    a0,b0=ne.ohpp(0);a1,b1=ne.ohpp(1);y=b0[1]+(b1[1]-.018-b0[1])*e;z=b0[2]+(OZ-b0[2])*cl(e/.2);b=v(0,y,z+(b1[2]-z)*cl((y-2.02)/.21));a=mix(a0,a1,e);h=cl((y-1.98)/.22)
    for k,q in RL:
        hd=SL((0,.71,-.71),U,h);pn=SL((0,.71,.71),Z3,h);a['arms'][k]=(grip(b+v(q*OG,0,0),hd,pn),(q*.45,-1,.40),tuple(hd),tuple(pn),1)
        for _ in range(3):J=Jp(a);d=J['w'+k]-J['s'+k];r=nz(v(d[0],0,d[2]));P=r+v(0,-.9*(1-cl(e/.5)),0);w=a['arms'][k];a['arms'][k]=(w[0],tuple(P))+tuple(w[2:])
    return a,b
def F_shp(s,e):
    f=TAB['db_shoulder_press'][0];s0=S();a0,_=f(s0,0);a1,_=f(S(),1);J0,J1=Jp(a0),Jp(a1);a=mix(a0,a1,e)
    if 0<e<1:      # forearms stay vertical, only the upper arms swing up
        for k in'LR':nd.put(a,k,SL(J0['e'+k]-J0['s'+k],J1['e'+k]-J1['s'+k],e),SL(J0['w'+k]-J0['e'+k],J1['w'+k]-J1['e'+k],min(1,e*3)))
    J=Jp(a);s.p[:]=s0.p[2:] if len(s0.p)>7 else s0.p
    DB=S()
    for k in'LR':dumb(DB,J['g'+k],(1,0,0),.045,.05)
    m=len(DB.p);s.p[:]=DB.p+s0.p[m:];return a,None
def P_face(e):
    if e in(0,1):return nc.facep(int(e))
    a=mix(nc.facep(0),nc.facep(1),e)
    for k,q in LR:      # elbow kept at shoulder height, pointing out
        for _ in range(4):
            J=Jp(a);sh,w=J['s'+k],J['w'+k];l1,l2=np.linalg.norm(J['e'+k]-sh),np.linalg.norm(w-J['e'+k]);x=nz(w-sh);D_=np.linalg.norm(w-sh);c=(l1*l1-l2*l2+D_*D_)/(2*D_);r=math.sqrt(max(1e-6,l1*l1-c*c));m=sh+x*c;u=nz(np.cross(x,U));u=u*np.sign(u[2]*q);b=nz(np.cross(u,x));b=b*np.sign(b[1] or 1);y=sh[1]-.013+.046*e
            sn=np.clip((y-m[1])/(r*b[1]),-1,1);P=u*math.sqrt(1-sn*sn)+b*sn;z=a['arms'][k];a['arms'][k]=(z[0],tuple(P))+tuple(z[2:])
    return a
def F_lun(top):
    a0,a1=ne.lunp(top)[0],ne.lunp(0)[0]
    def f(s,e):
        a=mix(a0,a1,e)
        if top==2:      # the foot steps back first, then he sinks
            u=cl(e/.70);w=cl((e-.12)/.88);p0,p1=v(*a0['legs']['L'][0]),v(*a1['legs']['L'][0]);h0,h1=v(*a0['hip']),v(*a1['hip']);a['hip']=v(*(h0*(1-e)+h1*e));a['hip'][1]=h0[1]+(h1[1]-h0[1])*w
            p=p0*(1-u)+p1*u+v(0,.05*math.sin(math.pi*u),0);r=lerp(a0['legs']['L'],a1['legs']['L'],u);h=a['hip'];d=p-h;M_=(TH+SH_)*.992
            if np.linalg.norm(d)>M_:d=d/np.linalg.norm(d)*M_
            a['legs']={**a['legs'],'L':(tuple(h+d),)+tuple(r[1:])}
        cs=ne.hang(a,.275,171,.75-.35*e);bells(s,cs);return a,{('quad','R'):1,('glute','R'):1}
    return f
def F_dip(s,e):
    ne.dbars(s);a=mixed(ne.dipp)(e);ne.footbell(s,a,(-.35,-.05,0),.025);return a,{('tri',''):1,('pec',''):1}
def F_two(n,foot=None):
    f=TAB[n][0];s0,s1=S(),S();a0,_=f(s0,0);a1,hi=f(s1,1)
    def g(s,e):
        a=norm(lerp(a0,a1,e));s.p[:]=[lerp(p,q,e) for p,q in zip(s0.p,s1.p)]
        if foot:L=dict(a['legs']);p,*r=L[foot];p0,p1=v(*a0['legs'][foot][0]),v(*a1['legs'][foot][0]);u=cl(e/.62);q=p0*(1-u)+p1*u+v(0,.045*math.sin(math.pi*u),0);L[foot]=(tuple(q),*r);a['legs']=L
        return a,hi
    return g
def F_rdl1():
    o=two_ends('db_sl_rdl',3,True);f=TAB['db_sl_rdl'][0];s0,s1=S(),S();a0,_=f(s0,0);a1,_=f(s1,1)
    def g(s,e):
        a=norm(lerp(a0,a1,e));a=arcs(a,a0,a1,e)
        if e>0:
            for _ in range(2):a=lowfoot(a)
        if 0<e<1:J0,J1=Jp(a0),Jp(a1);nd.put(a,'L',SL(J0['eL']-J0['sL'],J1['eL']-J1['sL'],e),SL(J0['wL']-J0['eL'],J1['wL']-J1['eL'],e))
        dumb(s,Jp(a)['gL'],(1,0,0));return a,None
    return g
def F_bench(s,e):
    a=mixed(lambda i:ten.benchp(i)[0],arms='LR')(e);J=Jp(a)
    for k in'LR':dumb(s,J['g'+k],(0,0,1),.045,.05)
    ten.benchx(s,-.88,.20,ten.BT);return a,None
def P_inc(e):
    if e in(0,1):return nc.incp(int(e))
    r=nc.incp(1);a=mix(nc.incp(0)[0],r[0],e,arms='LR');return (a,cs_(a))+r[2:]
def F_lat():
    f=TAB['db_lateral_lunge'][0];a0,_=f(S(),0);a1,_=f(S(),1);f0=v(*a0['legs']['L'][0])
    def g(s,e):
        a=norm(lerp(a0,a1,e));h=v(*a['hip']);d=lambda x:np.linalg.norm(v(*x['hip'])-f0);w=h-f0;h=f0+nz(w)*(d(a0)*(1-e)+d(a1)*e);up,fw=a['up'],a['fwd']      # the straight leg stays straight
        L=dict(a['legs']);p,*r=L['R'];p0,p1=v(*a0['legs']['R'][0]),v(*a1['legs']['R'][0]);u=cl(e/.62);L['R']=(tuple(p0*(1-u)+p1*u+v(0,.045*math.sin(math.pi*u),0)),*r);a['legs']=L;a['hip']=h
        c=h+up*.375+fw*.199;ax=nz(up-fw*.080);c=c-fw*.008;top=c+ax*.10;s.cone(c-ax*.12,top,.014,.014,mat=3);cyl(s,top,ax,.032,.062);cyl(s,c-ax*.10,ax,.032,.062)
        a['arms']={k:(tuple(c+ax*.020+v(q*.046,0,0)),(q*.45,-1,.05),tuple(ax+v(q*.36,0,0)),(-q,.36,0),.50) for k,q in RL};return a,None
    return g
E0=lambda n,**p:soft(TAB[n][0],**p)
ABD=[("t=math.radians(33)","t=math.radians(33*e)"),("if e else (.085,.095,.10)","if e else (.085+.9285*math.sin(t),hy-.9285*math.cos(t)+.0195,.10)"),(".2*math.sin(t) if e else 0",".2*math.sin(t)")]
bi={('bi',''):1}
# level = (at the start position, halfway, at the end position, in the pause there); kind L = lifting goes start -> end, D = end is the low position
FULL=(.70,1,1,1);TOPR=(1,.85,.55,.40);HARDTOP=(.45,.80,1,1)
G=dict(
 db_shoulder_press=(lambda:F_shp,'L',(1,1,.75,.55),(.40,.65,.95,.60)),
 bench_press=(lambda:E0('bench_press',bpp=lambda e:(lambda f:(f(e)))(mixed(nb2.bpp,gm))),'D',(.45,1,1,1),(.60,.80,.45,.45)),
 db_bench=(lambda:F_bench,'L',(1,1,.70,.50),(.35,.65,.90,.50),{('pec',''):1,('tri',''):2}),
 incline_db_press=(lambda:E0('incline_db_press',incp=P_inc),'L',(1,1,.70,.50),(.35,.65,.90,.50),{('upec',''):1,('tri',''):2}),
 overhead_press=(lambda:E0('overhead_press',ohpp=P_ohp),'L',(1,1,.75,.55),(.40,.70,1,.60)),
 goblet_squat=(lambda:E0('goblet_squat'),'D',(.35,.80,1,1),(.30,.60,1,1)),
 back_squat=(lambda:E0('back_squat',bsqp=soft(ne.bsqp)),'D',(.40,.85,1,1),None),
 db_bulgarian=(lambda:E0('db_bulgarian',bulp=soft(nc.bulp)),'D',(.45,.85,1,1),None),
 db_split_squat=(lambda:F_lun(1),'D',(.45,.85,1,1),None),
 db_reverse_lunge=(lambda:F_lun(2),'D',(.35,.70,1,1),None),
 db_lateral_lunge=(F_lat,'D',(.30,.65,1,1),(.25,.55,.90,.90)),
 db_step_up=(lambda:E0('db_step_up',stpp=lambda e:(lambda a:(a,ne.hang(a,.275,171,.75+.35*e)))(mixed(lambda i:ne.stpp(i)[0],leg=True)(e))),'L',(1,1,.60,.45),None),
 barbell_rdl=(lambda:F_hinge(22,'bb',ne.brdl),'D',(.35,.75,1,1),(.40,.75,1,1)),
 db_rdl=(lambda:F_hinge(16,'db',ne.drdl),'D',(.35,.75,1,1),(.40,.75,1,1)),
 cable_pull_through=(lambda:E0('cable_pull_through',pthp=P_pth),'D',(.55,.90,1,1),None),
 db_sl_rdl=(F_rdl1,'D',(.45,.70,1,1),(.50,1,.70,.70),{('ham','R'):1,('glute','R'):2},'both'),
 hip_thrust=(lambda:E0('hip_thrust'),'L',HARDTOP,None),
 db_hip_thrust=(lambda:E0('db_hip_thrust',dhtp=soft(ne.dhtp,hthr=soft(TAB['hip_thrust'][0]))),'L',HARDTOP,None),
 back_extension=(lambda:E0('back_extension'),'L',(.85,1,.85,.75),None),
 one_arm_row=(lambda:E0('one_arm_row',rowp=mixed(ten.rowp,lambda a:Jp(a)['gR'],arms='R')),'L',HARDTOP,(.30,.70,1,.90)),
 seated_row=(lambda:E0('seated_row',srowp=mixed(nc.srowp)),'L',HARDTOP,(.30,.70,1,.90)),
 one_arm_cable_row=(lambda:E0('one_arm_cable_row',oacp=mixed(ne.oacp)),'L',HARDTOP,None),
 face_pull=(lambda:E0('face_pull',facep=P_face),'L',HARDTOP,(.30,.70,1,1)),
 straight_arm_pulldown=(lambda:soft(TAB['straight_arm_pulldown'][0],[(x,y) for x,y in(('v(.86,2.14,0)','v(1.06,2.14,0)'),('v(.99,1.15,0)','v(1.19,1.15,0)'),('v(.94,2.24,0)','v(1.14,2.24,0)'),('v(.99,.02,0)','v(1.19,.02,0)'))],sapdp=soft(na.sapdp)),'L',(.80,1,1,1),(.45,.45,.45,.45)),
 weighted_pull_up=(lambda:E0('weighted_pull_up',wpp=mixed(ne.wpp)),'L',(.90,1,1,1),None),
 weighted_dips=(lambda:F_dip,'D',(.45,.80,1,1),None),
 pallof_press=(lambda:E0('pallof_press',pallp=mixed(nc.pallp)),'L',(.45,.75,1,1),None),
 cable_crunch=(lambda:E0('cable_crunch',ccrp=soft(ne.ccrp)),'L',HARDTOP,(.35,.70,.95,.95)),
 cable_curl=(lambda:E0('cable_curl',cucp=soft(ne.cucp)),'L',(.60,1,.95,.90),None),
 hammer_curl=(lambda:E0('hammer_curl',hamp=soft(ne.hamp)),'L',(.40,1,.80,.70),None),
 incline_db_curl=(lambda:E0('incline_db_curl',icup=soft(ne.icup)),'L',(.50,1,.80,.70),None),
 triceps_pushdown=(lambda:E0('triceps_pushdown',tpdp=soft(ne.tpdp)),'L',(.70,1,1,1),None),
 overhead_triceps_ext=(lambda:E0('overhead_triceps_ext',oxtp=soft(ne.oxtp)),'L',(.85,1,1,.90),None),
 wrist_curl=(lambda:E0('wrist_curl',curlp=soft(nb2.curlp)),'L',(.50,1,1,1),None),
 reverse_wrist_curl=(lambda:E0('reverse_wrist_curl',curlp=soft(nb2.curlp)),'L',(.50,1,1,1),None),
 lateral_raise=(lambda:E0('lateral_raise',lrp=soft(ne.lrp)),'L',(.20,.70,1,1),None),
 cable_lateral=(lambda:E0('cable_lateral',clp=soft(ne.clp)),'L',(.50,.90,1,1),None),
 cable_fly=(lambda:E0('cable_fly',flyp=soft(ne.flyp)),'L',(.70,1,1,1),None),
 cable_hip_abduction=(lambda:soft(TAB['cable_hip_abduction'][0],ABD),'L',(.40,.80,1,1),(.60,.75,.90,.90)),
 db_side_ext_rotation=(lambda:E0('db_side_ext_rotation',sxp=soft(nd.sxp)),'L',(.70,1,.85,.80),None),
)
G['slider_lateral_push']=(lambda:F_two('slider_lateral_push'),'D',(.70,.85,1,1),(.6,.7,.8,.8))
G['forearm_rotation']=(lambda:E0('forearm_rotation',frp=soft(nb2.frp)),'L',(.55,1,1,.90),(.40,.70,.70,.60))
CAM=dict(back_extension=(-45,26),slider_lateral_push=(-14,8),one_arm_row=(-50,38),hip_thrust=(14,-10),db_hip_thrust=(14,-10),straight_arm_pulldown=(-58,10))
PCH=lambda L_,s:float(np.interp(s,(0,.5,1),L_[:3]))
def out(n,cam3,hi,both,poses,plan,q=62):
    """poses [(pose,prims)], plan [(pose, level 1, level 2, ms)]"""
    t0=time.time();cam=tuple(cam3) if len(cam3)==6 else fitall([(a,p,0) for a,p in poses],*cam3);m=n+'_G';C={};H=[]
    for i,(a,p) in enumerate(poses):
        h=hi(i) if callable(hi) else hi
        def g(s,e,a=a,p=p):s.p[:]=list(p);return a,h
        r=draw(m,g,cam,NOA,True);X,J=r[1];M_=meas(J);H.append((round(X[:,1].min()*100,1),*[int(x) for x in M_.values()],*[round(math.degrees(math.acos(min(1,abs(nz(J['w'+k]-J['e'+k])[1]))))) for k in'LR']))
        for(j,l1,l2,ms) in plan:
            key=(j,round(l1,2),round(l2,2))
            if j==i and key not in C:studio.TENSE[m]=(l1,l2,both);C[key]=rgba(m).resize((500,500),Image.LANCZOS)
    A=[C[(j,round(x,2),round(y,2))] for j,x,y,_ in plan];os.makedirs('out/gl',exist_ok=True);p=f'out/gl/{n}.webp'
    A[0].save(p,save_all=True,append_images=A[1:],duration=[int(x[3]) for x in plan],loop=0,quality=q,method=6)
    k=len(poses);W=Image.new('RGB',(7*260,260*(-(-k//7))),(26,29,34));best={}
    for j,x,y,_ in plan:
        if j not in best or x+y>best[j][0]:best[j]=(x+y,C[(j,round(x,2),round(y,2))])
    for i in range(k):
        if i in best:y=best[i][1].resize((260,260));W.paste(y,(i%7*260,i//7*260),y)
    W.save(f'out/gl/{n}_sheet.png');print('GL',n,k,'poses',len(A),'frames',round(sum(x[3] for x in plan)/1000,1),'s',os.path.getsize(p)//1000,'kB',round(time.time()-t0),'s | low,elbL,elbR,kneeL,kneeR,foreL,foreR:',*H[::max(1,(k-1)//4)],flush=True)
K_=14
def go(n):
    fmk,kind,L1,L2,*r=G[n];F=fmk();hi=r[0] if r else TAB[n][0](S(),1)[1];both=len(r)>1;L2=L2 or (0,0,0,0);P=[]
    for i in range(K_):s=S();a,_=F(s,ez(i/(K_-1)));P.append((norm(dict(a)),s.p[:]))
    c=CAM.get(n) or TAB[n][1][4:6];k=K_;lv=lambda i,f:(f*PCH(L1,ez(i/(k-1))),f*PCH(L2,ez(i/(k-1))));pl=[]
    if kind=='L':      # starts in the end position, lowers, lifts
        pl=[(k-1,L1[3],L2[3],700)]+[(i,*lv(i,.62),160) for i in range(k-2,0,-1)]+[(0,.55*L1[0],.55*L2[0],250),(0,.8*L1[0],.8*L2[0],120)]+[(i,*lv(i,1),75) for i in range(1,k-1)]
    else:              # starts in the low position, lifts, lowers
        pl=[(k-1,L1[3]*.8,L2[3]*.8,250),(k-1,L1[3],L2[3],200)]+[(i,*lv(i,1),75) for i in range(k-2,0,-1)]+[(0,L1[0]*.8,L2[0]*.8,500)]+[(i,*lv(i,.65),160) for i in range(1,k-1)]
    out(n,c,hi,both,P,pl)
def x_bound():
    o,_,_=l_bound();hi=lambda i:o[i][2];lv=[.7,1,1,1,.6,.35,.35,.5,.8,1,1,.9];pl=[]
    for b in(12,0):pl+=[(b,1,1,250),(b,.7,.7,1750)]+[(b+i,lv[i],lv[i],70) for i in range(1,12)]
    out('skater_bound',(4,6),lambda i:{k:1 for k in o[i][2]},False,[x[:2] for x in o],pl)
def x_low():
    o,_,_=l_walk();lv=lambda p:float(np.interp(p%1,(0,.08,.35,.52,.62,.92,1),(.7,1,1,.6,.25,.25,.7)));out('low_walk',(-14,7),{('quad','R'):1,('glute','R'):1,('quad','L'):2,('glute','L'):2},True,[x[:2] for x in o],[(i,lv(i/24+.02),lv(i/24+.52),105) for i in range(24)])
def x_dead():
    o,sq,d=l_dead();lv=lambda i:.55+.45*ez((i if i<10 else i-9)/9);out('dead_bug',(8,14),{('abs',''):1},False,[x[:2] for x in o],[(i,lv(i),0,m) for i,m in zip(sq,d)])
def x_neg():
    o,_,_=l_neg();n=len(o)-1;pl=[(n,1,0,500)]+[(i,1,0,255) for i in range(n-1,0,-1)]+[(0,.6,0,500)]+[(i,.5,0,70) for i in range(3,n,3)];out('pull_up_negative',(18,3),{('lat',''):1},False,[x[:2] for x in o],pl)
def x_carry():
    b=ne.farp()[0];P=[];sp=.86
    def foot(p,z):
        p%=1
        if p<.55:u=ez(np.clip((p-.32)/.23,0,1));return ((.23-sp*p,.076+.095*u,z),(1,0,0),(1-.2*u,-.6*u,0))
        u=(p-.55)/.45;e=ez(u);x0=.23-sp*.55;w=ez(min(1,u/.6));return ((x0+(.23-x0)*e,.171*(1-e)+.076*e+.05*math.sin(math.pi*u),z),(1,.05,0),(.8+.2*w,-.6*(1-w)+.2*math.sin(math.pi*u)*w,0))
    for i in range(20):
        p=i/20+.02;a=dict(b);a['hip']=v(0,.972+.010*math.cos(4*math.pi*(p-.27)),0);a['legs']={'R':foot(p,.09),'L':foot(p+.5,-.09)};a['arms']={};cs=ne.hang(a,.285,172);s=S();bells(s,cs,(1,0,0),.055,.062)
        for j in range(-4,5):
            x=j*.43-(sp*i/20)%.43+.1
            if -.75<x<.75:s.box(v(x,.003,0),v(.012,.003,.30))
        P.append((norm(a),s.p[:]))
    out('farmers_carry',(36,7),{('flex',''):1,('ext',''):1,('trap',''):2},False,P,[(i,1,.9,55) for i in range(20)])
def x_pull(n,c3,hi,L1,L2,both,k):
    o,_,_=LP[n][0]();lv=lambda i,f:(f*float(np.interp(i/(k-1),(0,.4,.75,1),L1)),f*float(np.interp(i/(k-1),(0,.4,.75,1),L2)));a,b=L1[0],L2[0]
    pl=[(0,.05,.05,350),(0,a/2,b/2,130),(0,a,b,220)]+[(i,*lv(i,1),75) for i in range(1,k-1)]+[(k-1,L1[3],L2[3],180),(k-1,.6*L1[3],.6*L2[3],450)]+[(i,*lv(i,.65),2000/(k-2)) for i in range(k-2,0,-1)];out(n,c3,hi,both,[x[:2] for x in o],pl)
def x_trap():x_pull('trap_bar_deadlift',(0,3),{('quad',''):1,('glute',''):2},(1,.9,.5,.3),(.70,.85,1,1),True,16)
def x_dl():x_pull('deadlift',(-34,11),{('ham',''):1,('glute',''):1,('erec',''):2},(.7,.85,1,1),(1,1,.7,.45),False,12)
X=dict(skater_bound=x_bound,low_walk=x_low,dead_bug=x_dead,pull_up_negative=x_neg,farmers_carry=x_carry,trap_bar_deadlift=x_trap,deadlift=x_dl)
if __name__=='__main__':
    A=sys.argv[1:]
    if A[0]=='check':
        for n in(A[1:] or G):
            try:
                F=G[n][0]()
                for e in(0,.35,.7,1):s=S();a,_=F(s,e);J=Jp(norm(dict(a)));print(n,e,len(s.p),{k:int(x) for k,x in meas(J).items()},flush=True)
            except Exception as x:import traceback;print('FAIL',n,repr(x),traceback.format_exc().splitlines()[-3:],flush=True)
    else:
        for n in A:
            try:X[n]() if n in X else go(n)
            except Exception as x:import traceback;print('FAIL',n,repr(x),traceback.format_exc().splitlines()[-4:],flush=True)
