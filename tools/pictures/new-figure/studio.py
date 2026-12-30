"""New figure (real body mesh) in the picture style: pose(), muscles, props, outline, arrow."""
import sys;sys.path.insert(0,'/home/claude/w')
import colours as K
from batch5 import *
import skin,os
from look import BODY,posed
from skin import masks,pose,normals,ras,rot
import pickle
from muscles import build,field,relief,strands,SETS,OV
F='out/BODY.pkl'
if os.path.exists(F) and os.path.getmtime(F)>max(os.path.getmtime(f) for f in('skin.py','mesh.py','look.py','muscles.py')):B,D_=pickle.load(open(F,'rb'))
else:
    B=BODY();D_=build(B);pickle.dump((B,D_),open(F,'wb'))
LA=np.linalg.norm(B.J['l-elbow']-B.J['l-shoulder']),np.linalg.norm(B.J['l-hand']-B.J['l-elbow'])
FJ=[f'finger-{k}-{m}' for k in(2,3,4,5) for m in(1,2,3,4)]
def ang(a,b,c):a,b,c=map(np.asarray,(a,b,c));return math.degrees(math.acos(np.clip(nz(a-b)@nz(c-b),-1,1)))
def meas(P):return {k+s:round(ang(P[a+s],P[b+s],P[c+s])) for k,a,b,c in(('elbow','s','e','w'),('knee','h','k','a')) for s in'LR'}
def straight(deg):return math.sqrt(LA[0]**2+LA[1]**2-2*LA[0]*LA[1]*math.cos(math.radians(deg)))
GO=[.108,.031]     # centre of a closed fist from the wrist: along the hand, out from the palm
def grip(c,hd,pn):hd=nz(v(*hd));pn=nz(v(*pn)-hd*(hd@v(*pn)));return tuple(v(*c)-hd*GO[0]-pn*GO[1])
def floor(X,cam,n):
    k=np.exp(-np.clip(X[:,1],0,9)/.05);Y=X.copy();Y[:,1]=.002*k;b=ras(Y,np.tile([0,1.,0],(len(X),1)),B.Q,k,k*0,k*0,'out/fl',cam,n);return blur(b[...,7]*(b[...,0]==1),14)*.9
DEEP=.0060
FIB,OF=strands(B,D_)
W_=B.S2@(B.S1@B.W);LIMW=1-np.clip(W_[:,[i for i,b in enumerate(B.bn) if not b.startswith(('root','pelvis','spine','neck','clavicle','shoulder','upper','lower','breast'))]].sum(1)*1.7,0,1)
Y0=(B.S2@(B.S1@B.X))[:,1];LIMW*=1-np.clip((Y0-B.J['neck'][1]-.055)/.05,0,1)
_X0=B.S2@(B.S1@B.X);_h=B.J['l-upper-leg'];CRE=np.exp(-(((np.abs(_X0[:,0])-.115)/.085)**2+((_X0[:,1]-_h[1]-.005)/.080)**2+((_X0[:,2]-_h[2]-.075)/.085)**2)**2)      # front hip fold: inner layer stays at the skin
for _s,_c in((1,'l-'),(-1,'r-')):      # inside of the elbow and back of the knee: same
    for _j,_o,_r in(('elbow',(-.0,.012,.030),.050),('knee',(0,0,-.035),.055)):CRE=np.maximum(CRE,np.exp(-(((_X0-B.J[_c+_j]-np.array(_o))/_r)**2).sum(1)**2))
BEL=np.clip(np.max([D_[f'ab{i}{s}'] for i in(1,2,3,4) for s in'LR']+[D_[f'ser{i}{s}'] for i in(1,2,3) for s in'LR'],0)/.006+.5,0,1)      # belly and ribs: quieter      # 0 on head, hands and feet: plain skin there
for _ in range(10):LIMW=.5*LIMW+.5*(B.FA@LIMW)
def draw(n,f,cam,ar,hold=False,N=1040):
    P[n]=(None,cam);AR[n]=ar;res={}
    if hold:HOLD.add(n)
    for e in((1,) if hold else(1,0)):
        s=S();a,hi=f(s,e);X,J=pose(B,**a);N_=normals(X,B.Q);z=np.zeros(len(X));b=ras(X,N_,B.Q,z,z,z,'out/look',cam,N);bd=b[...,0]==1;FB=FIB
        for (m_,sd_),lv_ in hi.items():
            for g_ in SETS[m_]:
                for s_ in(sd_ or 'LR'):
                    if g_+s_ in OF:FB=np.where(D_[g_+s_]>0,OF[g_+s_],FB)
        ed,es,m1,m2=field(D_,hi)
        for _ in range(3):ed,es,m1,m2=[.45*x+.55*(B.FA@x) for x in(ed,es,m1,m2)]
        thin=np.clip(LIMW,0,1);Xm=X+N_*((relief(ed)*(1-.95*BEL)-DEEP)*thin*(1-CRE))[:,None];b2=ras(Xm,normals(Xm,B.Q),B.Q,ed,m1,m2,'out/look',cam,N);r2=ras(Xm,N_,B.Q,LIMW*(1-.42*BEL),FB,es,'out/look',cam,N);b2[...,11]=r2[...,9];b2[...,6]=r2[...,7];b2[...,5]=r2[...,8];b2.astype('<f4').tofile(f'out/P_{n}_{e}m.buf')
        s.p=[q for q in s.p if q[1]>1.5];qf=f'out/P_{n}_{e}q.buf'
        if s.p:
            q=render(s,f'P_{n}_{e}q',cam,N);qm=(q[...,0]>1)&(q[...,0]<9)
            from scipy.spatial import cKDTree      # contact shadow of the body on the equipment
            C_=v(*cam[:3]);y_,p_=math.radians(cam[4]),math.radians(cam[5]);bk=v(math.sin(y_)*math.cos(p_),math.sin(p_),math.cos(y_)*math.cos(p_));R_=v(math.cos(y_),0,-math.sin(y_));U_v=np.cross(bk,R_);iy,ix=np.where(qm)
            wp=C_+((ix+.5)/N*2-1)[:,None]*cam[3]*R_+(1-(iy+.5)/N*2)[:,None]*cam[3]*U_v+(3-q[iy,ix,4])[:,None]*bk;d_=cKDTree(X[::3]).query(wp,distance_upper_bound=.12)[0];print('   nearest equipment cm',round(d_.min()*100,1),flush=True) if e else 0;ao=np.zeros(qm.shape);ao[iy,ix]=np.exp(-np.maximum(d_-.004,0)/.028);np.save(f'out/P_{n}_{e}ao.npy',ao.astype('f4'));qa=np.where(q[...,0]==9,(1-q[...,5])*.6+(1-q[...,6])*.25,0)
        elif os.path.exists(qf):os.remove(qf);qa=0
        else:qa=0
        sh=np.clip(floor(X,cam,N)+qa,0,1);fl=~bd&(sh>.004);b[...,0]=np.where(fl,9,b[...,0]);b[...,5]=np.where(fl,1-sh/.85,1);b[...,6]=np.where(fl,1-sh/.85,1)
        b.astype('<f4').tofile(f'out/P_{n}_{e}b.buf');res[e]=(X,J);ms=meas(J);print(n,'end' if e else 'start',ms,*[f'!! {k} {x}' for k,x in ms.items() if x<(35 if 'elbow' in k else 60)],flush=True)
    return res

hx=K.hx
SKIN=hx('#6FD0FF');MUS=hx('#7DA2C4');BONE=hx('#A9C3D6');OR=np.array([1.,.40,.13]);YE=np.array([1.,.76,.24])
TEN,FS,GRV=.90,.42,.05
_r=np.random.RandomState(5);_n=[_r.uniform(-1,1,4096) for _ in range(2)]
def strand(s):
    o=0
    for n_,wl,a in((_n[0],.0062,.62),(_n[1],.0125,.55)):
        x=s/wl+900;i=np.floor(x).astype(int);f=x-i;f=f*f*(3-2*f);o=o+a*(n_[i%4096]*(1-f)+n_[(i+1)%4096]*f)
    return o
def comp(n,bg):
    """equipment, muscle body, thin glowing skin on top; start position as outline"""
    b,q=load(n,1);m=np.fromfile(f'out/P_{n}_1m.buf','<f4').reshape(1040,1040,12);o=bg.copy();B1=b[...,0]==1;Q=(q[...,0]>1)&(q[...,0]<9);fz=lambda b,M:np.where(M,b[...,4],9.);zb,zq=fz(b,B1),fz(q,Q);c=K.PAL['alpha']
    mx=lambda o,a,col:o*(1-a[...,None])+a[...,None]*col;aa=lambda M:np.clip(blur(M.astype(float),.8),0,1);L=nz(v(-.5,.9,.75))
    fl=b[...,0]==9;o=mx(o,.5*np.clip(np.where(fl,(1-b[...,5])*.6+(1-b[...,6])*.25,0),0,1),np.zeros(3))
    if n not in HOLD:
        b0,q0=load(n,0);B0=b0[...,0]==1;Q0=(q0[...,0]>1)&(q0[...,0]<9);gl=np.zeros(B1.shape);gf=np.zeros(B1.shape)
        for x0,M0,x1,M1 in((b0,B0,b,B1),(q0,Q0,q,Q)):
            mv=blur((M0&(~M1|(np.abs(x0[...,4]-x1[...,4])>.012))).astype(float),5)>.5;y=x0.copy();y[...,0]=M0;y[...,4]=0;y[...,1:4]=[0,0,1]
            gl=np.maximum(gl,edges(y,.04,-1)*(blur(mv.astype(float),4)>.35));gf=np.maximum(gf,(mv&M0)*(.35+.65*(1-np.clip(x0[...,3],0,1))))
        o=mx(o,gf*.5,c['gf']);o=mx(o,.95*np.clip(blur(gl,2.2)*2.6,0,1),c['ln'])
    AO=blur(np.load(f'out/P_{n}_1ao.npy')*Q,2.5)/np.maximum(blur(Q.astype(float),2.5),.05) if Q.any() else 0
    def eq(o,M,a):
        t=(c['sk'][0]+c['sk'][1]*(1-np.clip(q[...,3],0,1))**1.8+c['sk'][2]*np.clip(q[...,1:4]@L,0,1))*(1-.62*AO);return mx(o,aa(M)*a,np.clip(c['st']*t[...,None],0,1))
    o=eq(o,Q&((zq>=zb)|~B1),.96)
    if n in FRONT:      # start outline may pass in front of equipment, never in front of the figure
        fr=blur((Q&~B1&(np.minimum(fz(b0,B0),fz(q0,Q0))<zq-.02)).astype(float),1.2);o=mx(o,gf*.5*fr,c['gf']);o=mx(o,.95*np.clip(blur(gl,2.2)*2.6,0,1)*fr,c['ln'])
    # muscle layer
    M=m[...,0]==1;nn=np.clip(m[...,3],0,1);lam=np.clip(m[...,1:4]@L,0,1);e=m[...,7];on=np.clip(m[...,6],0,1);step=lambda x,w:np.clip(.5+x/w,0,1)
    Bf=M.astype(float);S_=lam*Bf;hp=lambda r:S_-blur(S_,r)/np.maximum(blur(Bf,r),.02);t=(.25+.86*lam**1.2)*np.clip(1+.38*hp(7)+.34*hp(24),.5,1.5)
    ss=lambda x,a,b_:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b_-a),0,1));sub=np.exp(-(m[...,11]/.0050)**2)*ss(e,.002,.008)*on;gr=np.exp(-(e/.0030)**2)*on;be=(ss(e,-.013,.012)-.55*sub)*on
    fb=strand(m[...,5])*ss(e,.0030,.0105)*on**2*M;fb=fb/(1+(np.abs(np.gradient(m[...,5],axis=0))+np.abs(np.gradient(m[...,5],axis=1)))/.0045)**2      # no strands where they would be finer than the picture
    base=BONE*(1-be[...,None])*TEN+MUS*be[...,None];a1=ss(m[...,8],-.001,.005);a2=ss(m[...,9],-.001,.005)*(1-a1);t=t*(1+FS*fb)
    col=np.clip(base*t[...,None]*np.array([.88,.96,1.04]),0,1);w=((.58+.54*lam)*np.clip(1+.45*hp(7)+.35*hp(24),.55,1.4)*(1+FS*.8*fb))[...,None]
    fade=(.72+.28*be)[...,None];TN=TENSE.get(n);k1,k2=(1.,1.) if TN is None else (.20+.80*TN[0],.20+.80*TN[1]);c2_=YE if TN is None or not TN[2] else OR;br=lambda x:1. if TN is None else .82+.33*x
    if TN is not None:a1,a2=a1*k1,a2*k2
    col=col*(1-a2[...,None])+a2[...,None]*np.clip(c2_*w*fade*br(TN[1] if TN else 0),0,1);col=col*(1-a1[...,None])+a1[...,None]*np.clip(OR*w*fade*1.05*br(TN[0] if TN else 0),0,1);col=col*(1-GRV*gr[...,None])
    ok=M&B1&(np.abs(m[...,4]-b[...,4])<.022);ok=ok.astype(float);wt=blur(ok,5);fill=np.dstack([blur(col[...,i]*ok,5) for i in range(3)])/np.maximum(wt,.02)[...,None];col=np.where((ok>0)[...,None],col,np.where((wt>.03)[...,None],fill,col*.5))      # folds where the inner layer would show through
    o=mx(o,aa(M)*.97,col)
    # skin: clear in the middle, glowing toward the edge
    ns=np.clip(b[...,3],0,1);zz=np.where(B1,b[...,4],9.);ed_=np.zeros(B1.shape)
    for ax in(0,1):
        for k_ in(3,-3):ed_=np.maximum(ed_,(np.roll(zz,k_,ax)-zz>.05)*B1)
    prox=np.clip(blur(ed_,11)*3.4,0,1);f=(1-ns)**1.7*(.12+.88*prox);ls=np.clip(b[...,1:4]@L,0,1);h=np.clip(b[...,1:4]@nz(v(-.35,.55,1)),0,1)**26
    hot=np.clip(a1+a2,0,1);al=np.clip(SK0+SK1*f,0,.92)*(1-.80*hot);sc=np.clip(SKIN*(.50+.62*f+.26*ls)[...,None],0,1);o=mx(o,aa(B1)*al,sc);o=mx(o,aa(B1)*h*.05*np.clip(m[...,6],0,1),np.array([.86,.96,1.]))
    if n in FRONTB:
        fr=blur((B1&(np.minimum(fz(b0,B0),fz(q0,Q0))<np.minimum(zb,zq)-.02)).astype(float),1.2);o=mx(o,gf*.35*fr,c['gf']);o=mx(o,.95*np.clip(blur(gl,2.2)*2.6,0,1)*fr,c['ln'])
    G_=a1*Bf if TN is None else (a1*TN[0]**2*1.7+(a2*TN[1]**2*1.7 if TN[2] else 0))*Bf;g=np.clip(blur(G_,15)*.30,0,1)*(1-np.clip(G_,0,1));o=mx(o,g,np.array([1,.42,.14]))
    return eq(o,Q&(zq<zb)&B1,.96)
TENSE={}      # name -> (tension of area 1, of area 2, area 2 also orange): muscles light up with the effort
FRONT={'db_bench','one_arm_row'}
FRONTB=set()      # start outline also in front of the figure (PT's wish: the start lies in front of the belly)
SK0,SK1=.10,.95
def rgba(n):
    k=comp(n,np.zeros((1040,1040,3)));w=comp(n,np.ones((1040,1040,3)));a=np.clip(1-(w-k).mean(-1),0,1);c=np.where(a[...,None]>.003,k/np.maximum(a,.003)[...,None],0)
    e=im8(np.dstack([np.clip(c,0,1),a]));e.alpha_composite(svg(AR[n](P[n][1],n).replace('#FFFFFF','#3FA0EA').replace('#0A1730','none')));return e
