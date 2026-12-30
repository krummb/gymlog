"""Short loops: python3 loops.py name ...  -> out/loop/<name>.webp (500 px, transparent). Each entry gives poses and times."""
from extra import *
from loop import lerp
from PIL import Image
import os,time,ten,t1,na,nd,ne,nc
ez=lambda t:t*t*(3-2*t)
def norm(a):a['up']=nz(v(*a['up']));a['fwd']=nz(v(*a['fwd']));return a
def arcs(a,a0,a1,t,floor=()):
    """feet that move keep the leg length between start and end"""
    h0,h1,h=[np.asarray(x['hip'],float) for x in(a0,a1,a)];L_=dict(a['legs'])
    for q in L_:
        p0,p1,p=[np.asarray(x['legs'][q][0],float) for x in(a0,a1,a)]
        if np.linalg.norm(p1-p0)>.03:w=p-h;d=(1-t)*np.linalg.norm(p0-h0)+t*np.linalg.norm(p1-h1);L_[q]=(tuple(h+w*d/np.linalg.norm(w)),)+tuple(L_[q][1:])
    a['legs']=L_;return a
def two_ends(n,k,legarc=False,after=None):
    f=TAB[n][0];s0,s1=S(),S();a0,_=f(s0,0);a1,hi=f(s1,1);o=[]
    for i in range(k):
        t=ez(i/(k-1));a=norm(lerp(a0,a1,t))
        if legarc:a=arcs(a,a0,a1,t)
        if after:a=after(a,t)
        o.append((a,[lerp(p,q,t) for p,q in zip(s0.p,s1.p)],hi))
    return o
def pingpong(o,up,down,h0,h1):
    k=len(o);seq=list(range(k))+list(range(k-2,0,-1));d=[up]*(k-1)+[h1]+[down]*(k-2);d[0]=h0;return o,seq,d
def lowfoot(a,side='L'):
    X,_=pose(B,**a);m=reg('foot.'+side,'toe')&(X[:,0]<-.02 if side=='L' else X[:,0]>-9);y=X[m&(X[:,2]<0),1].min()
    if y<.004:p,*r=a['legs'][side];h=np.asarray(a['hip']);w=v(*p)-h;L=dict(a['legs']);L[side]=((p[0]-.02,p[1]+.008-y,p[2]),*r);a['legs']=L
    return a
def l_rdl():
    def after(a,t):
        if t>0:
            for _ in range(2):a=lowfoot(a)
        return a
    return pingpong(two_ends('db_sl_rdl',12,True,after),110,85,700,600)      # lowering slower than coming up
def l_deadlift():
    from t1 import dls,dlb,dlp,plates
    h1,u1,b1=dlb(*dls());KN=dls()[0];h0=v(-.025,1.004,0);u0=nz(v(.03,1,0));lk=v(.62,.78,0);hi=t1.dl(S(),1)[1];o=[];m=LEGM
    for i in range(12):
        t=ez(i/11);s_=1-t;cl=lambda x:ez(min(1,max(0,x)))      # from the floor: the knees straighten first, then the trunk rises
        def fk(s_):sk=math.radians(14*(1-cl(s_/.40)));kn=KN+(164-KN)*cl(s_/.72);p=v(0,.076,0)+SH_*v(math.sin(sk),math.cos(sk),0);a_=math.radians(270-math.degrees(sk)-kn);return p+TH*v(math.cos(a_),math.sin(a_),0)
        h=fk(s_)+(h0-fk(1))*s_+(h1-fk(0))*(1-s_);w_=cl((s_-.22)/.78);th=(1-w_)*math.atan2(u1[1],u1[0])+w_*math.atan2(u0[1],u0[0]);up=v(math.cos(th),math.sin(th),0);x=(1-t)*.122+t*b1[0];a=dlp(h,up,v(x,.5,0),1);a['look']=nz((1-t)*u0+t*lk)
        for _ in range(5):
            for k,q in LR:c=togrip(a,k,lambda y,q=q:(x,y,q*.25),.83-.6*t,171)
            X=pose(B,**a)[0];g=np.hypot(X[m,0]-x,X[m,1]-c[1]).min()-.0145-.003
            if g<0 or .1<t<.9:x-=g if g<0 else min(g,.03)
        s=S();b=v(x,max(c[1],.205),0);plates(s,b,.68,.19)
        for k,q in LR:r=a['arms'][k];a['arms'][k]=(grip(b+v(0,0,q*.25),D,(-1,0,0)),)+tuple(r[1:])
        print('deadlift',i,'bar',b.round(3),'gap',round((g+.003)*100,1));o.append((a,s.p[:],hi))
    return pingpong(o[::-1],70,110,700,700)      # starts at the floor
def l_trap(k=16):
    """the knees straighten while the back angle stays, then the hips come through; bar straight up and down"""
    a1,gy1=ne.tbp(1);a0,gy0=ne.tbp(0);hi=ne.tbar(S(),1)[1];keep=ne.tbp;o=[];J=Jp(a1);KN=ang(J['hR'],J['kR'],J['aR']);h1,h0=v(*a1['hip']),v(*a0['hip']);A=lambda u:math.atan2(u[1],u[0]);cl=lambda x:ez(min(1,max(0,x)))
    def fk(s):sk=math.radians(17*(1-cl(s/.45)));kn=KN+(163-KN)*cl(s/.80);p=v(0,.076,0)+SH_*v(math.sin(sk),math.cos(sk),0);a_=math.radians(270-math.degrees(sk)-kn);return p+TH*v(math.cos(a_),math.sin(a_),0)
    for i in range(k):
        s_=ez(i/(k-1));h=fk(s_)+(h0-fk(1))*s_+(h1-fk(0))*(1-s_);w_=cl((s_-.25)/.75);th=(1-w_)*A(a1['up'])+w_*A(a0['up']);a=dict(a1);a['hip']=h;a['up']=v(math.cos(th),math.sin(th),0);a['fwd']=v(math.sin(th),-math.cos(th),0);a['look']=nz((1-w_)*nz(v(*a1['look']))+w_*nz(v(*a0['up'])));a['legs']=lerp(a1['legs'],a0['legs'],s_);a['arms']=dict(a1['arms'])
        for q_,q in LR:c=togrip(a,q_,lambda y,q=q:(.05,y,q*.285),gy1+(gy0-gy1)*s_,171)
        ne.tbp=lambda e:(a,c[1]);s=S();ne.tbar(s,1);ne.tbp=keep;o.append((a,s.p[:],hi));print('trap',i,'knee/trunk',round(ang(*[Jp(a)[x] for x in('hR','kR','aR')])),round(math.degrees(th)),'grip y',c[1].round(3))
    return o,list(range(k))+list(range(k-2,0,-1)),[600]+[67]*(k-2)+[600]+[140]*(k-2)
def l_row(k=16):
    """upper arm swings back around the shoulder, forearm hangs; nothing else moves"""
    a1,_=ten.rowp(1);a0,_=ten.rowp(0);J1,J0=Jp(a1),Jp(a0);hi=ten.orow(S(),1)[1];o=[];dr=lambda J,a,b:nz(J[b]-J[a]);b1,b0=ten.rowp,None
    for i in range(k):
        t=ez(i/(k-1));a=dict(a1);a['arms']=dict(a1['arms']);u=nz((1-t)*dr(J1,'sR','eR')+t*dr(J0,'sR','eR'));d=nz((1-t)*dr(J1,'eR','wR')+t*dr(J0,'eR','wR'));a['arms']['R']=lerp(a1['arms']['R'],a0['arms']['R'],t);nd.put(a,'R',u,d);c=Jp(a)['gR'];ten.rowp=lambda e:(a,c);s=S();ten.orow(s,1);ten.rowp=b1;o.append((a,s.p[:],hi))
    return o,list(range(k))+list(range(k-2,0,-1)),[1000]+[140]*(k-2)+[400]+[67]*(k-2)
def l_press(n):return pingpong(two_ends(n,12),70,115,600,500)
def l_slide():return pingpong(two_ends('slider_lateral_push',12),110,110,500,500)
def l_neg():
    o=two_ends('pull_up_negative',18);J=[Jp(x[0])['hip'][1] for x in o]
    if J[0]>J[-1]:o=o[::-1]
    up=list(range(0,17,3));down=list(range(17,0,-1));return o,up+down,[600]+[60]*(len(up)-1)+[600]+[255]*(len(down)-1)
def l_dead():
    a0=nd.deadp(0);a1=nd.deadp(1);hi={('abs',''):1};o=[]
    m=lambda p:(p[0],p[1],-p[2]);f=lambda r:tuple(m(x) if not np.isscalar(x) else x for x in r)
    def mir(a):a=dict(a);a['legs']={'L':f(a['legs']['R']),'R':f(a['legs']['L'])};a['arms']={'L':f(a['arms']['R']),'R':f(a['arms']['L'])};return a
    A=[]
    for i in range(10):
        t=ez(i/9);a=arcs(norm(lerp(a0,a1,t)),a0,a1,t);a['legs']={**a['legs'],'R':a0['legs']['R']};a['arms']=dict(a0['arms']);th=math.radians(90+t*(90-16.7));d=v(math.cos(th),math.sin(th),-.04*(1-t));a['arms']['R']=((-.6,.4,.17),(0.3*(1-t),t,1-.7*t),tuple(d),(0,-.5*t,-1),.1);aim(a,'R',d,170);A.append((a,[],hi))
    o=A+[(mir(a),[],hi) for a,_,_ in A[1:]];s1=list(range(10))+list(range(8,0,-1));s2=[0]+list(range(10,19))+list(range(17,9,-1));d=[500]+[140]*8+[600]+[110]*8;return o,s1+s2,d+d
def l_bound():
    a0,_=na.boundp(-1);a4,_=na.boundp(1);hy=a0['hip'][1];hi=lambda K:{('glute',K):1,('gmed',K):1,('quad',K):2}
    def key(hip,up,L,Rr,t):
        a=lerp(a0,a4,t);a['hip']=v(*hip);a['up']=nz(v(*up));f=v(0,-a['up'][2],a['up'][1]);a['fwd']=nz(f);a['legs']={'L':L,'R':Rr};return a
    # push out to the side, low hop (hips +11 cm), trunk keeps leaning forward, push leg straightens sideways
    F=(0,0,1);T=[0,.28,.48,.68,1];K=[a0,
     key((-.005,hy+.085,-.245),(.05,.85,.50),((.13,.17,-.22),(.1,.1,1),(.1,-.25,1)),((-.25,.135,-.02),(-.12,0,1),(-.05,-.38,.92)),.30),
     key((.070,hy+.110,-.25),(.04,.85,.51),((.245,.118,.0),(.1,.1,1),(.1,-.10,1)),((-.43,.165,-.13),(-.1,-.1,1),(-.15,-.45,.85)),.52),
     key((.120,hy+.065,-.262),(.03,.845,.53),((.25,.078,0),(.05,0,1),(.1,0,1)),((-.31,.25,-.40),(0,-.2,1),(-.05,-.7,.3)),.76),a4]
    def go(k):
        o=[]
        for i in range(k):
            t=i/(k-1);j=min(3,sum(t>=x for x in T[1:]));u=(t-T[j])/(T[j+1]-T[j]);u=ez(u) if j in(0,3) else u;o.append((norm(lerp(K[j],K[j+1],u)),[],hi('R' if t<.5 else 'L')))
        return o
    m=lambda p:(-p[0],p[1],p[2]);f=lambda r:tuple(m(x) if not np.isscalar(x) else x for x in r)
    def mir(a):
        a=dict(a);[a.__setitem__(k,v(*m(a[k]))) for k in('hip','up','fwd','look')];a['legs']={'L':f(a['legs']['R']),'R':f(a['legs']['L'])};a['arms']={'L':f(a['arms']['R']),'R':f(a['arms']['L'])};return a
    A=go(13);C=[(mir(a),p,{(g,'L' if s=='R' else 'R'):x for (g,s),x in h.items()}) for a,p,h in A];o=A+C[1:-1]
        # the foot he pushes from stays on the floor
    for n_,(a,p,h) in enumerate(o):
        i=n_%12;sd='R' if n_<12 else 'L'
        if 0<i<5:
            X,_=pose(B,**a);y=X[reg('foot.'+sd,'toe')&((X[:,0]<0) if sd=='R' else (X[:,0]>0)),1].min();L=dict(a['legs']);p0,*r=L[sd];L[sd]=((p0[0],p0[1]-y,p0[2]),*r);a['legs']=L
    return o,list(range(12,24))+list(range(12)),([2000]+[65]*11)*2
def l_walk():
    b=ten.lowp();o=[];hi={('quad',''):1,('glute',''):2};N_=24
    def foot(p,z):
        p%=1
        if p<.55:
            x=.13-1.2*p;u=ez(np.clip((p-.30)/.25,0,1));return ((x,.076+.104*u,z),(1,0,0),(1-.2*u,-.6*u,0))
        u=(p-.55)/.45;e=ez(u);x=-.53+.66*e;y=.180*(1-e)+.076*e+.085*math.sin(math.pi*u);w=ez(min(1,u/.6));return ((x,y,z),(1,.05,0),(.8+.2*w,-.6*(1-w)+.18*math.sin(math.pi*u)*w,0))
    for i in range(N_):
        p=i/N_+.02;a=dict(b);a['legs']={'R':foot(p,.095),'L':foot(p+.5,-.095)};s=S()
        for j in range(-4,5):
            x=j*.4-(1.2*i/N_)%.4+.1
            if -.95<x<.95:s.box(v(x,.003,0),v(.012,.003,.30))
        o.append((a,s.p[:],hi))
    return o,list(range(N_)),[105]*N_
LEGM=reg('upperleg','lowerleg')
LP=dict(db_sl_rdl=(l_rdl,-28,8),deadlift=(l_deadlift,-34,11),trap_bar_deadlift=(l_trap,0,3),one_arm_row=(l_row,-50,38),db_bench=(lambda:l_press('db_bench'),-62,28),incline_db_press=(lambda:l_press('incline_db_press'),46,26),slider_lateral_push=(l_slide,-14,8),pull_up_negative=(l_neg,18,3),dead_bug=(l_dead,8,14),skater_bound=(l_bound,4,6),low_walk=(l_walk,-14,7))
def fitall(o,yaw,pit,mar=1.05):
    f,r,u=basis(yaw,pit);h0=2.2;c=v(0,.9,0);M=0
    for a,p,_ in o[::max(1,len(o)//6)]+[o[-1]]:
        s=S();s.p=[q for q in p if q[1]>1.5];X,J=pose(B,**a);_,bd,q=look('',(s,X,J,{}),(*c,h0,yaw,pit));M=M|bd|q
    iy,ix=np.where(M);w=lambda i:((i+.5)/n0*2-1)*h0;x0,x1,y0,y1=w(ix.min()),w(ix.max()),-w(iy.max()),-w(iy.min());c=c+r*(x0+x1)/2+u*(y0+y1)/2;return (*c,max(x1-x0,y1-y0)/2*mar,yaw,pit)
def build(n,q=70):
    fn,yaw,pit=LP[n];o,seq,dur=fn();cam=fitall(o,yaw,pit);t0=time.time();F=[];C=[]
    for i,(a,p,hi) in enumerate(o):
        def g(s,e,a=a,p=p,hi=hi):s.p[:]=list(p);return a,hi
        r=draw(n+'_L',g,cam,NOA,True);X,J=r[1];F.append(rgba(n+'_L').resize((500,500),Image.LANCZOS));C.append((round(X[:,1].min()*100,1),round(J['head'][1],3),*meas(J).values()))
    os.makedirs('out/loop',exist_ok=True)
    for i,m in enumerate(F):m.save(f'out/loop/{n}_{i:02d}.png')
    A=[F[i] for i in seq];assert len(seq)==len(dur),(len(seq),len(dur));pth=f'out/loop/{n}.webp';A[0].save(pth,save_all=True,append_images=A[1:],duration=dur,loop=0,quality=q,method=4)
    print('LOOP',n,len(o),'poses',len(seq),'frames',round(sum(dur)/1000,1),'s',os.path.getsize(pth)//1000,'kB, render',round(time.time()-t0),'s');[print('  ',i,*c) for i,c in enumerate(C)];sys.stdout.flush()
    c=6;W=Image.new('RGB',(c*300,300*(-(-len(F)//c))),(26,29,34))
    for i,m in enumerate(F):t=m.resize((300,300));W.paste(t,(i%c*300,i//c*300),t)
    W.save(f'out/loop/{n}_sheet.png')
def tense(n,cam3,hi,lev,plan,both,q=66):
    """same movement, colour follows the effort. lev(s,down)->(area1, area2); plan = list of (pose, down, ms, own levels or None)"""
    o,_,_=LP[n][0]();yaw,pit=cam3;cam=fitall(o,yaw,pit);k=len(o);m=n+'_T';C={};A=[];D_ms=[]
    for i,(a,p,_) in enumerate(o):
        def g(s,e,a=a,p=p):s.p[:]=list(p);return a,hi
        draw(m,g,cam,NOA,True)
        for (j,down,ms,own) in plan:
            if j!=i:continue
            l=own or lev(i/(k-1),down);key=(i,round(l[0],2),round(l[1],2))
            if key not in C:studio.TENSE[m]=(l[0],l[1],both);C[key]=rgba(m).resize((500,500),Image.LANCZOS)
    for (j,down,ms,own) in plan:l=own or lev(j/(k-1),down);A.append(C[(j,round(l[0],2),round(l[1],2))]);D_ms.append(ms)
    p=f'out/loop/{n}_tense.webp';A[0].save(p,save_all=True,append_images=A[1:],duration=D_ms,loop=0,quality=q,method=4);print('TENSE',n,len(A),'frames',sum(D_ms)/1000,'s',os.path.getsize(p)//1000,'kB',flush=True)
    W=Image.new('RGB',(6*300,300*(-(-len(A)//6))),(26,29,34))
    for i,x in enumerate(A):y=x.resize((300,300));W.paste(y,(i%6*300,i//6*300),y)
    W.save(f'out/loop/{n}_tense_sheet.png')
sm=lambda x:ez(min(1,max(0,x)))
def plan(k,up,down,l0,brace,top):return [(0,0,350,l0),(0,0,130,tuple((x+y)/2 for x,y in zip(l0,brace))),(0,0,220,brace)]+[(i,0,up,None) for i in range(1,k-1)]+[(k-1,0,600,top)]+[(i,1,down,None) for i in range(k-2,0,-1)]
def t_trap():
    # thighs work most from the floor while the knees straighten, glutes take over as the hips come through; less on the way down
    def lev(x,dn):s=ez(x);f=.62 if dn else 1.;return f*(1-.70*sm((s-.15)/.65)),f*(.50+.50*sm((s-.20)/.45))
    tense('trap_bar_deadlift',(0,3),{('quad',''):1,('glute',''):2},lev,plan(16,67,140,(.05,.05),(1.,.50),(.30,1.)),True)
def t_dead():
    # area 1 = hamstrings and glutes, area 2 = low back (yellow) that holds the whole time
    def lev(x,dn):s=ez(x);f=.62 if dn else 1.;return f*(.65+.35*sm((s-.1)/.45)),f*(1-.55*sm((s-.35)/.6))
    tense('deadlift',(-34,11),{('ham',''):1,('glute',''):1,('erec',''):2},lev,plan(12,80,190,(.05,.05),(.65,1.),(1.,.40)),False)
if __name__=='__main__':
    for n in sys.argv[1:]:globals()[n]() if n.startswith('t_') else build(n)
