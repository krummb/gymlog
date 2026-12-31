import math,subprocess,json
from mesh import *
from scipy.spatial.transform import Rotation as Ro, Slerp
v3=lambda *a:np.array(a,float)
nz=lambda a:np.asarray(a,float)/np.linalg.norm(a)
def fr2(d,n):
    d=nz(d);n=nz(n-d*np.dot(n,d));return np.column_stack([d,n,np.cross(d,n)])
def swing(a,b):
    a,b=nz(a),nz(b);c=np.cross(a,b);s=np.linalg.norm(c);w=a@b
    if s<1e-8:return np.eye(3) if w>0 else Ro.from_rotvec(math.pi*nz(np.cross(a,[.3,.5,.8]))).as_matrix()
    return Ro.from_rotvec(c/s*math.atan2(s,w)).as_matrix()
def mix(A,B,t):
    r=Ro.from_matrix(A.T@B).as_rotvec();return A@Ro.from_rotvec(r*t).as_matrix()
rot=lambda ax,deg:Ro.from_rotvec(nz(ax)*math.radians(deg)).as_matrix()
RIG=json.load(open(D+'rigs/standard/rig.default.json'));RIG=RIG.get('bones',RIG)
WG=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
def cc(nv,faces):
    """one Catmull-Clark step as a sparse matrix + new quads"""
    E={};ef=[];
    for i,f in enumerate(faces):
        for a,b in zip(f,np.roll(f,-1)):
            k=(min(a,b),max(a,b))
            if k not in E:E[k]=len(E);ef.append([])
            ef[E[k]].append(i)
    ne=len(E);nf=len(faces);R_,C_,W_=[],[],[]
    def add(r,c,w):R_.append(r);C_.append(c);W_.append(w)
    vf=[[] for _ in range(nv)];ve=[[] for _ in range(nv)]
    for i,f in enumerate(faces):
        for a in f:vf[a].append(i);add(nv+i,a,1/len(f))
    for (a,b),e in E.items():
        ve[a].append((e,b));ve[b].append((e,a));r=nv+nf+e
        if len(ef[e])==2:
            add(r,a,.25);add(r,b,.25)
            for i in ef[e]:
                for q in faces[i]:add(r,q,.25/len(faces[i]))
        else:add(r,a,.5);add(r,b,.5)
    for a in range(nv):
        if not ve[a]:add(a,a,1);continue
        bd=[b for e,b in ve[a] if len(ef[e])<2]
        if bd:
            add(a,a,.75)
            for b in bd[:2]:add(a,b,.125)
            continue
        n=len(ve[a]);add(a,a,(n-3)/n+ 1/n)
        for e,b in ve[a]:add(a,b,1/(n*n))
        for i in vf[a]:
            for q in faces[i]:add(a,q,1/(n*n*len(faces[i])))
    S=sp.csr_matrix((W_,(R_,C_)),shape=(nv+nf+ne,nv));nq=[]
    for i,f in enumerate(faces):
        m=len(f)
        for j in range(m):
            a,b,p=f[j],f[(j+1)%m],f[j-1];nq.append([a,nv+nf+E[(min(a,b),max(a,b))],nv+i,nv+nf+E[(min(a,p),max(a,p))]])
    return S,nq
def normals(X,Q):
    Q=np.asarray(Q);n=np.cross(X[Q[:,2]]-X[Q[:,0]],X[Q[:,3]]-X[Q[:,1]]);N=np.zeros_like(X)
    for k in range(4):np.add.at(N,Q[:,k],n)
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
class Body:
    chin=1.622;chest=14
    def __init__(s,X,height=1.84,faceless=True):
        ids=np.array(sorted(G['body']));h=X[ids,1].max()-X[ids,1].min();X=X*height/h;c=cubes(X);y0=X[ids,1].min();X=X-[0,y0,0]
        s.J={k:p-[0,y0,0] for k,p in c.items()}
        mp=-np.ones(len(V),int);mp[ids]=range(len(ids));faces=[[mp[i] for i in f] for f,g in zip(F,FG) if g=='body']
        s.X=X[ids];s.faces=faces
        if faceless:s.noface()
        n=len(s.X);bn=list(WG);W=np.zeros((n,len(bn)))
        for j,b in enumerate(bn):
            for i,w in WG[b]:
                if mp[i]>=0:W[mp[i],j]=w
        s.bn=bn;s.W=W/np.maximum(W.sum(1),1e-9)[:,None]
        E=set()
        for f in s.faces:
            for a,b in zip(f,f[1:]+f[:1]):E.add((a,b));E.add((b,a))
        r,cc_=np.array(list(E)).T;A=sp.csr_matrix((np.ones(len(r)),(r,cc_)),shape=(n,n));s.A=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
        s.S1,q=cc(n,s.faces);s.S2,s.Q=cc(s.S1.shape[0],q);s.Q=np.array(s.Q)
        s.plain();s.rest_mush()
    def noface(s):
        """erase eyes, nose and lips: smooth membrane over the face; keeps ears, jaw and chin"""
        X=s.X;n=len(X);e=(s.J['l-eye']+s.J['r-eye'])/2
        S=(X[:,1]>s.chin)&(X[:,1]<e[1]+.050)&(X[:,2]>e[2]-.028-.25*abs(X[:,1]-e[1]+.02))&(abs(X[:,0])<.064)
        E=[(a,b) for f in s.faces for a,b in zip(f,f[1:]+f[:1])];a,b=np.array(E).T
        A=sp.csr_matrix((np.ones(2*len(a)),(np.r_[a,b],np.r_[b,a])),shape=(n,n));A.data[:]=1
        from scipy.sparse.csgraph import connected_components as ccmp
        o=np.where(~S)[0];k,l=ccmp(A[o][:,o]);big=np.bincount(l).argmax();S[o[l!=big]]=True
        L=(sp.identity(n)-sp.diags(1/np.asarray(A.sum(1)).ravel())@A).tocsr();I=np.where(S)[0];O=np.where(~S)[0]
        Y=X.copy();Y[I]=sl.spsolve(L[I][:,I].tocsc(),-L[I][:,O]@X[O])                       # even spread, no overshoot
        # outer surface as radius over (height, angle) round an axis through the head, fitted to the skin around the face
        from scipy.interpolate import RBFInterpolator as RI
        z0=.045;pol=lambda P:(np.column_stack([P[:,1]*1.,np.arctan2(P[:,0],P[:,2]-z0)*.09]),np.hypot(P[:,0],P[:,2]-z0))
        q,r=pol(X);near=np.asarray(A@A@A@A@S.astype(float)).ravel()>0
        K=(~S)&near&(X[:,1]>1.615)&(X[:,2]>z0)&(r>.055)&(abs(q[:,1])<.09*1.75)
        c=np.array([(1.745,.153),(1.72,.1550),(1.695,.1545),(1.665,.1505),(1.64,.1435),(1.622,.1350)]);cq=np.column_stack([c[:,0],0*c[:,0]])
        f=RI(np.r_[q[K],cq],np.r_[r[K],c[:,1]-z0],kernel='thin_plate_spline',smoothing=2e-6);qi,_=pol(Y[I]);ri=f(qi);th=qi[:,1]/.09
        Y[I]=np.column_stack([np.sin(th)*ri,Y[I,1],z0+np.cos(th)*ri]);b=S|near
        for _ in range(6):
            Z=A@Y/np.asarray(A.sum(1));Y=np.where((b&(X[:,1]>1.60)&(r>.055))[:,None],.5*Y+.5*np.asarray(Z),Y)
        d=np.linalg.norm((Y-np.array([0,1.622,.118]))/[.060,.040,.050],axis=1);m=np.clip(1.25-d,0,1)[:,None]      # soft, rounded chin
        for _ in range(70):Y=Y+m*.6*(np.asarray(A@Y/np.asarray(A.sum(1)))-Y)
        s.X=Y;s.face=S
    def plain(s):
        """neutral, doll-like surface: plain pelvis front, flat nipples and navel"""
        X=s.X.copy();h=(s.J['l-upper-leg']+s.J['r-upper-leg'])/2;ax=abs(X[:,0]);sm_=lambda a:np.clip(a,0,1)**2*(3-2*np.clip(a,0,1))
        arm=s.W[:,[i for i,b in enumerate(s.bn) if b.startswith(('upperarm','lowerarm','wrist','finger','metac'))]].sum(1)>.2
        y=X[:,1]-h[1];pel=sm_((.075-ax)/.03)*sm_((.10-y)/.04)*sm_((y+.115)/.03)*sm_((X[:,2]-h[2]-.0)/.03)
        nav=sm_((.045-ax)/.02)*sm_((.05-abs(X[:,1]-h[1]-.125))/.02)*(X[:,2]>0)
        ch=sm_((.13-abs(X[:,1]-s.J['l-shoulder'][1]+.115))/.05)*(X[:,2]>.03)*(ax<.19)*~arm
        for m,n in((pel,60),(nav,40),(ch,s.chest)):
            for _ in range(n):X=X+(m*.6)[:,None]*(s.A@X-X)
        for q in(1,-1):
            c_=(X[:,0]*q>.03)&(X[:,0]*q<.15)&(abs(X[:,1]-s.J['l-shoulder'][1]+.13)<.07)&~arm;I=np.where(c_)[0];sz=np.array([np.linalg.norm(X[s.A.indices[s.A.indptr[k]:s.A.indptr[k+1]]]-X[k],axis=1).mean() for k in I]);p=X[I[np.argsort(sz)[:12]]].mean(0)   # the finest mesh is there
            d_=np.linalg.norm((X-p)[:,:2],axis=1);fr=(X[:,2]>p[2]-.06)&~arm;I=fr&(d_<.050);K=fr&(d_>.050)&(d_<.085)
            from scipy.interpolate import RBFInterpolator as RI
            X=X.copy();X[I,2]=RI(X[K,:2],X[K,2],kernel='thin_plate_spline',smoothing=1e-5)(X[I,:2])
        # full inner thighs and a plain, rounded pelvic floor: no hole between the legs
        g_=lambda a:np.exp(-a*a);ax=abs(X[:,0]);y=X[:,1]-h[1];z=X[:,2]-h[2];mid=np.clip((z+.055)/.03,0,1)*np.clip((.13-z)/.03,0,1)
        dy=-.017*g_(ax/.034)*g_((y+.075)/.045)*mid;dz=.011*g_(ax/.045)*g_((y+.045)/.05)*np.clip((z-.02)/.03,0,1)
        dx=-.017*g_(ax/.050)*g_((y+.135)/.065)*(y<-.06)*~arm;nx=np.where(ax>.004,np.maximum(ax+dx,.0025),ax);X=np.column_stack([np.sign(X[:,0])*nx,X[:,1]+dy,X[:,2]+dz])
        m=sm_((.075-ax)/.03)*sm_((.13-abs(y+.08))/.05)*sm_((z+.05)/.03)
        for _ in range(8):X=X+(m*.5)[:,None]*(s.A@X-X)
        s.X=X
    def frames(s,X):
        N=normals4(X,s.faces);d=(s.A@X)-X;t=X[s.nb]-X;t-=N*(t*N).sum(1)[:,None];t/=np.linalg.norm(t,axis=1)[:,None]+1e-12;return np.stack([t,N,np.cross(t,N)],2)
    def smooth(s,X,n=10):
        for _ in range(n):X=.5*X+.5*(s.A@X)
        return X
    def rest_mush(s):
        s.nb=np.array([f for f in (s.A.indices[s.A.indptr[i]] for i in range(len(s.X)))])
        Y=s.smooth(s.X);s.dl=np.einsum('nji,nj->ni',s.frames(Y),s.X-Y)
def normals4(X,faces):
    N=np.zeros_like(X)
    F4=np.array([f if len(f)==4 else list(f)+[f[-1]] for f in faces]);n=np.cross(X[F4[:,2]]-X[F4[:,0]],X[F4[:,3]]-X[F4[:,1]])
    for k in range(4):np.add.at(N,F4[:,k],n)
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)
def ras(X,N,Q,w1,w2,mat,name,cam,n=1040):
    T=np.vstack([Q[:,[0,1,2]],Q[:,[0,2,3]]]).astype('<i4');A=np.column_stack([X,N,w1,w2,mat]).astype('<f4')
    with open(name+'.msh','wb') as f:np.array([len(A),len(T)],'<i4').tofile(f);A.tofile(f);T.tofile(f)
    subprocess.run(['./ras',name+'.msh',name+'.buf',str(n),*map(str,cam)],check=True);return np.fromfile(name+'.buf','<f4').reshape(n,n,12)

PIT=.045
ang_=lambda a,b:math.degrees(math.acos(np.clip(nz(a)@nz(b),-1,1)))
def polyd(P,poly):
    """signed distance (inside +) from points P(n,2) to a polygon"""
    q=np.array(poly,float);d=np.full(len(P),9e9);ins=np.zeros(len(P),bool)
    for a,b in zip(q,np.roll(q,-1,0)):
        e=b-a;w=P-a;t_=np.clip((w@e)/(e@e),0,1);d=np.minimum(d,np.linalg.norm(w-t_[:,None]*e,axis=1))
        c=(a[1]<=P[:,1])!=(b[1]<=P[:,1]);x=a[0]+(P[:,1]-a[1])*e[0]/(e[1] if abs(e[1])>1e-9 else 1e-9);ins^=c&(P[:,0]<x)
    return np.where(ins,d,-d)
def rnd(poly,k=3):
    q=np.array(poly,float)
    for _ in range(k):q=np.stack([.75*q+.25*np.roll(q,-1,0),.25*q+.75*np.roll(q,-1,0)],1).reshape(-1,2)
    return q
# muscles: limb ones in (t along the bone, degrees around it: 0 front, + outside, 180 back); torso ones in (degrees round the trunk: 0 front, 90 side, 180 back; height 0 hip .. 1 shoulder)
LIMB=dict(ham=('ul',[(.13,110),(.30,95),(.62,105),(.93,118),(.99,132),(.80,160),(.74,182),(.80,205),(.97,232),(.90,246),(.60,255),(.30,258),(.13,235),(.10,175)]),
 quad=('ul',[(.10,10),(.16,62),(.34,92),(.62,92),(.84,62),(.93,22),(.90,-12),(.95,-42),(.84,-72),(.62,-66),(.38,-42),(.16,-14)]),
 calf=('ll',[(.03,120),(.14,98),(.32,100),(.50,120),(.58,150),(.52,178),(.60,205),(.52,240),(.32,262),(.14,258),(.03,235),(.06,180)]),
 delt=('ua',[(-.26,-25),(-.36,40),(-.36,100),(-.30,170),(.02,205),(.22,170),(.40,125),(.54,92),(.44,55),(.30,0),(.14,-50),(-.04,-80),(-.20,-62)]),
 rdelt=('ua',[(-.28,150),(-.10,205),(.12,205),(.30,160),(.46,112),(.28,112),(.02,118),(-.20,124)]),
 tri=('ua',[(.12,215),(.16,170),(.34,140),(.62,135),(.84,160),(.92,182),(.84,215),(.60,240),(.32,245)]),
 bi=('ua',[(.22,10),(.34,42),(.62,48),(.86,20),(.93,0),(.86,-25),(.62,-50),(.34,-45)]))
TRUNK=dict(erec=[(172,.03),(158,.06),(152,.25),(156,.55),(163,.80),(174,.92),(179,.70),(178,.30)],
 pec=[(4,.70),(6,.95),(22,1.04),(45,1.03),(66,.93),(58,.78),(38,.66),(16,.64)],
 lat=[(170,.10),(150,.22),(122,.42),(98,.62),(96,.80),(112,.86),(140,.80),(165,.62),(176,.35)],
 abs=[(1,-.02),(16,.02),(24,.25),(25,.62),(12,.66),(1,.62)],
 glute=[(176,.10),(150,.16),(122,.10),(108,-.04),(112,-.20),(140,-.27),(170,-.24),(177,-.10)],
 gmed=[(146,.18),(120,.24),(94,.22),(82,.14),(92,.02),(104,-.06),(122,.06)])
def masks(B):
    """fine-mesh muscle masks in the rest pose, name+side -> signed value (0.5 on the border)"""
    X=B.S2@(B.S1@B.X);M={};J=B.J;hy=(J['l-upper-leg']+J['r-upper-leg'])/2;sy=(J['l-shoulder']+J['r-shoulder'])/2
    W=B.S2@(B.S1@B.W);bn=B.bn;isarm=W[:,[k for k,b in enumerate(bn) if b.startswith(('upperarm','lowerarm','wrist','finger','metac'))]].sum(1)
    for sd,q,c in(('L',1,'l-'),('R',-1,'r-')):
        for m,(bo,poly) in LIMB.items():
            a,b={'ul':('upper-leg','knee'),'ll':('knee','ankle'),'ua':('shoulder','elbow')}[bo];a,b=J[c+a],J[c+b];d=b-a;L=np.linalg.norm(d);d=d/L
            f=nz(v3(0,0,1)-d*d[2]) if bo!='ua' else nz(v3(0,.35,1)-d*(d@v3(0,.35,1)));o=np.cross(d,f);o=o*np.sign(o[0]*q+ (0 if bo!='ua' else 1e-9))
            if bo=='ua':o=nz(v3(q*.6,.8,0)-d*(d@v3(q*.6,.8,0)));f=np.cross(d,o)*q
            w=X-a;t_=w@d/L;x,y=w@o,w@f;th=np.degrees(np.arctan2(x,y));r=np.hypot(x,y);P=rnd(poly);R0=.055 if bo!='ua' else .042
            best=np.full(len(X),-9.)
            for sh in(-360,0,360):best=np.maximum(best,polyd(np.column_stack([t_*L,np.radians(th+sh)*R0]),P*[L,math.pi/180*R0]))
            side=(X[:,0]*q>-.004)&(r<.13);side&=(isarm<.5) if bo!='ua' else (W[:,[bn.index(p+'.'+sd) for p in('upperarm01','upperarm02','shoulder01','clavicle')]].sum(1)>.30)
            M[m+sd]=np.where(side,np.clip(.5+best/.010,0,1),0)
        ax=np.array([0,0,(hy[2]+sy[2])/2-.005]);yh=(X[:,1]-hy[1])/(sy[1]-hy[1]);th=np.degrees(np.arctan2(X[:,0]*q,X[:,2]-ax[2]))
        for m,poly in TRUNK.items():
            k=np.array([math.pi/180*.13,sy[1]-hy[1]]);dd=polyd(np.column_stack([th,yh])*k,rnd(poly)*k);M[m+sd]=np.where((isarm<.45)&(X[:,0]*q>-.002),np.clip(.5+dd/.010,0,1),0)
    # short shorts: waist to just below the buttocks
    leg=np.where(X[:,0]>0,1,-1);top=hy[1]+.095-.02*np.clip(X[:,2]*8,-1,1);bot=hy[1]-.135+.035*np.clip(abs(X[:,0])/.16,0,1)
    M['shorts']=np.where(isarm<.3,np.clip(.5+np.minimum(top-X[:,1],X[:,1]-bot)/.006,0,1),0)
    a,b=np.concatenate([np.column_stack([B.Q[:,i],B.Q[:,(i+1)%4]]) for i in range(4)]).T;n=len(X);A=sp.csr_matrix((np.ones(2*len(a)),(np.r_[a,b],np.r_[b,a])),shape=(n,n));A=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    for k in M:
        m=M[k].astype(float)
        for _ in range(8 if k!='shorts' else 3):m=.5*m+.5*(A@m)
        M[k]=np.clip(.5+(m-.5)*1.7,0,1)
    return M

SPN=['spine05','spine04','spine03','spine02','spine01']
def pose(B,hip,up,fwd,legs,arms,look=None,headc=None,bend=0,twist=0,shrug=1.,fine=True,soft=(),press=None,belly=0):
    """same arguments as body.person; returns posed fine vertices and the joints"""
    hip,up,fwd=map(lambda a:np.asarray(a,float),(hip,up,fwd));up=nz(up);fwd=nz(fwd-up*(fwd@up));lf=np.cross(up,fwd);J=B.J;P={};R={};O={}
    H0=(J['l-upper-leg']+J['r-upper-leg'])/2;L=np.linalg.norm(J['neck']-H0);C=np.column_stack([lf,up,fwd])
    def fr(y):
        t=min(max(y,0),1);f=math.radians(bend)*t;tw=math.radians(twist)*(.2*min(t/.4,1)+.8*min(max(t-.4,0)/.45,1))
        u=up*math.cos(f)+fwd*math.sin(f);w=fwd*math.cos(f)-up*math.sin(f);return np.column_stack([lf*math.cos(tw)-w*math.sin(tw),u,w*math.cos(tw)+lf*math.sin(tw)])
    def setb(b,Rm,o0,o):R[b]=Rm;O[b]=(np.asarray(o0),np.asarray(o))      # x -> Rm(x-o0)+o
    ap=lambda b,x:R[b]@(np.asarray(x)-O[b][0])+O[b][1]
    for b in('root','pelvis.L','pelvis.R'):setb(b,C,H0,hip)
    par='root';js=['pelvis','spine-4','spine-3','spine-2','spine-1','neck']
    for b,a,z_ in zip(SPN,js,js[1:]):
        m=((J[a]+J[z_])/2-H0)[1]/L;setb(b,fr(m) if bend or twist else C,J[a],ap(par,J[a]));par=b
    T=fr(1);hu=nz(look) if look is not None else T[:,1]
    hf=nz(T[:,2]-hu*(T[:,2]@hu)) if abs(hu@T[:,2])<.95 else nz(-T[:,1]*np.sign(hu@T[:,2])+hu*(T[:,1]@hu)*np.sign(hu@T[:,2]));HR=np.column_stack([np.cross(hu,hf),hu,hf])
    nk=[J['neck']+(J['head']-J['neck'])*k for k in(0,1/3,2/3)]
    for i,b in enumerate(('neck01','neck02','neck03')):setb(b,mix(T,HR,(i+1)/4),nk[i],ap(par,nk[i]));par=b
    setb('head',HR,J['head'],ap('neck03',J['head']));P['head']=ap('head',(J['head']+J['head-2'])/2);P['hip']=hip
    for sd,q,c in(('L',1,'l-'),('R',-1,'r-')):
        # ---- leg
        an,pole,ft=[np.asarray(a,float) for a in legs[sd][:3]];h=ap('root',J[c+'upper-leg']);l1=np.linalg.norm(J[c+'knee']-J[c+'upper-leg']);l2=np.linalg.norm(J[c+'ankle']-J[c+'knee'])
        d=an-h;Dd=min(np.linalg.norm(d),(l1+l2)*.9995);u=nz(d);x=(l1*l1-l2*l2+Dd*Dd)/(2*Dd);n=nz(pole-u*(pole@u));kn=h+u*x+n*math.sqrt(max(0,l1*l1-x*x));an=h+u*Dd
        d1,d2=nz(kn-h),nz(an-kn);n1=nz(n-d1*(n@d1));n2=nz(n-d2*(n@d2));r1=J[c+'knee']-J[c+'upper-leg'];r2=J[c+'ankle']-J[c+'knee']
        F1=fr2(d1,n1)@fr2(r1,v3(0,0,1)).T;F2=fr2(d2,n2)@fr2(r2,v3(0,0,1)).T
        S1=swing(C@nz(r1),d1)@C;m1=(J[c+'upper-leg']+J[c+'knee'])/2
        setb('upperleg01.'+sd,mix(S1,F1,.5),J[c+'upper-leg'],h);setb('upperleg02.'+sd,F1,J[c+'knee'],kn)
        setb('lowerleg01.'+sd,F2,J[c+'knee'],kn);setb('lowerleg02.'+sd,F2,J[c+'ankle'],an)
        ft=nz(ft);dn=nz(d2*(ft@n2)-n2*(ft@d2));dn=nz(dn-ft*(dn@ft));f0=nz((J[c+'toe-2-1']-J[c+'ankle'])*[1,0,1]);setb('foot.'+sd,fr2(ft,dn)@fr2(f0,v3(0,-1,0)).T,J[c+'ankle'],an)
        if len(legs[sd])>3 and legs[sd][3]:      # toes bend up (degrees) when the heel lifts
            Rt_=Ro.from_rotvec(nz(np.cross(ft,-dn))*math.radians(legs[sd][3])).as_matrix()@R['foot.'+sd]
            for k_ in range(1,6):setb(f'toe{k_}-1.{sd}',Rt_,J[f'{c}toe-{k_}-1'],ap('foot.'+sd,J[f'{c}toe-{k_}-1']))
        P['h'+sd],P['k'+sd],P['a'+sd]=h,kn,an
        # ---- arm: shoulder blade and collarbone first
        A_=arms[sd];wr,pole,hd=[np.asarray(a,float) for a in A_[:3]];pn=np.asarray(A_[3],float) if len(A_)>3 and A_[3] is not None else -T[:,0]*q;cu=A_[4] if len(A_)>4 else .12
        ch='spine01';s0=ap(ch,J[c+'shoulder']);a_=T.T@nz(wr-s0);el_=math.degrees(math.acos(np.clip(-a_[1],-1,1)))
        up_=max(0,el_-45)*.27*shrug;fo=max(-14,min(13,15*a_[2]))*min(1,el_/60)
        Rc=T@rot([0,0,1],q*up_)@rot([0,1,0],-q*fo);cl=ap(ch,J[c+'clavicle']);setb('clavicle.'+sd,Rc,J[c+'clavicle'],cl);setb('shoulder01.'+sd,Rc,J[c+'clavicle'],cl)
        sh=ap('clavicle.'+sd,J[c+'shoulder']);r1=J[c+'elbow']-J[c+'shoulder'];r2=J[c+'hand']-J[c+'elbow'];l1,l2=np.linalg.norm(r1),np.linalg.norm(r2)
        d=wr-sh;Dd=min(np.linalg.norm(d),(l1+l2)*.9985);u=nz(d);x=(l1*l1-l2*l2+Dd*Dd)/(2*Dd);n=nz(pole-u*(pole@u));el=sh+u*x+n*math.sqrt(max(0,l1*l1-x*x));wr=sh+u*Dd
        d1,d2=nz(el-sh),nz(wr-el);hz=np.cross(d1,-n);h0=nz(np.cross(r1,r2))
        F1=fr2(d1,hz)@fr2(r1,h0).T;F2=fr2(d2,hz)@fr2(r2,h0).T;S1=swing(Rc@nz(r1),d1)@Rc
        setb('upperarm01.'+sd,mix(S1,F1,.18),J[c+'shoulder'],sh);setb('upperarm02.'+sd,F1,J[c+'elbow'],el);setb('lowerarm01.'+sd,F2,J[c+'elbow'],el)
        hc0=nz(J[c+'finger-3-1']-J[c+'hand']);sp0=J[c+'finger-2-1']-J[c+'finger-5-1'];p0=nz(np.cross(sp0,hc0));p0=p0*np.sign(p0@(J[c+'finger-3-4']-J[c+'finger-3-1']-hc0*((J[c+'finger-3-4']-J[c+'finger-3-1'])@hc0)))
        HF=fr2(nz(hd),pn)@fr2(hc0,p0).T;setb('wrist.'+sd,HF,J[c+'hand'],wr)
        tw=swing(HF@nz(r2),d2)@HF;setb('lowerarm02.'+sd,mix(F2,tw,.62),J[c+'hand'],wr)
        for k in range(1,5):setb(f'metacarpal{k}.{sd}',HF,J[c+'hand'],wr)
        hx=nz(np.cross(HF@hc0,HF@p0))
        X6=A_[5] if len(A_)>5 else None
        P['tips'+sd]=[]
        for k in range(2,6):
            HK,hk,ck=HF,hx,cu
            if X6:S6=Ro.from_rotvec((HF@p0)*math.radians(X6[0][k-2])*-q).as_matrix();HK=S6@HF;hk=S6@hx;ck=X6[1][k-2]
            o=ap('wrist.'+sd,J[f'{c}finger-{k}-1']);ang=0
            for m,g in((1,42),(2,70),(3,75)):
                ang+=ck*g;Rn=Ro.from_rotvec(hk*math.radians(ang)).as_matrix()@HK;setb(f'finger{k}-{m}.{sd}',Rn,J[f'{c}finger-{k}-{m}'],o);o=ap(f'finger{k}-{m}.{sd}',J[f'{c}finger-{k}-{m+1}'])
            P['tips'+sd].append(o)
        # thumb: closes across the fingers (targets in the hand frame: along the hand, out from the palm, toward the little finger)
        s0_=nz(J[c+'finger-5-1']-J[c+'finger-2-1']);s0_=nz(s0_-hc0*(s0_@hc0)-p0*(s0_@p0));C0=np.column_stack([hc0,p0,s0_]);T0=[J[f'{c}finger-1-{m}'] for m in(1,2,3,4)]
        T1=[T0[0]]+[J[c+'hand']+C0@v3(*x) for x in(((.062,.032,-.045),(.098,.054,-.040),(.112,.068,-.014)) if cu>=0 else ((.070,.010,-.050),(.106,.012,-.070),(.137,.012,-.080)))]
        if X6:T1=[T0[0]]+[J[c+'hand']+C0@v3(*x) for x in X6[2]]
        o=T0[0];Rt=np.eye(3)
        for m in(1,2,3):
            a_,b_=T0[m]-T0[m-1],T1[m]-T1[m-1];ct_=1 if X6 else cu if cu>=0 else min(1,-cu/.15);dn_=nz(nz(a_)*(1-ct_)+nz(b_)*ct_);Rt=swing(nz(Rt@a_),dn_)@Rt
            setb(f'finger1-{m}.{sd}',HF@Rt,T0[m-1],HF@(o-J[c+'hand'])+wr);o=o+dn_*np.linalg.norm(a_)
        P['tips'+sd].append(HF@(T1[3]-J[c+'hand'])+wr)
        P['s'+sd],P['e'+sd],P['w'+sd]=sh,el,wr;P['g'+sd]=wr+nz(hd)*.108+nz(pn-nz(hd)*(pn@nz(hd)))*.031
    if not fine:return None,P
    # ---- skin: dual quaternions, then keep the detail while smoothing the joints
    par_={b:RIG[b]['parent'] for b in B.bn if b in RIG};bs=[]
    for b in B.bn:
        k=b
        if b.startswith('breast'):k='spine02'
        while k not in R:k=par_.get(k) or 'head'
        bs.append(k)
    QR=np.array([Ro.from_matrix(R[k]).as_quat()[[3,0,1,2]] for k in bs]);tr=np.array([O[k][1]-R[k]@O[k][0] for k in bs])
    ref=QR[B.bn.index('spine03')];QR*=np.where(QR@ref<0,-1,1)[:,None]
    for i,b in enumerate(B.bn):      # stay on the parent's side, so blends take the short way
        p=par_.get(b)
        if p in B.bn and QR[i]@QR[B.bn.index(p)]<0:QR[i]*=-1
    qm=lambda a,b:np.stack([a[:,0]*b[:,0]-a[:,1]*b[:,1]-a[:,2]*b[:,2]-a[:,3]*b[:,3],a[:,0]*b[:,1]+a[:,1]*b[:,0]+a[:,2]*b[:,3]-a[:,3]*b[:,2],a[:,0]*b[:,2]-a[:,1]*b[:,3]+a[:,2]*b[:,0]+a[:,3]*b[:,1],a[:,0]*b[:,3]+a[:,1]*b[:,2]-a[:,2]*b[:,1]+a[:,3]*b[:,0]],1)
    QD=.5*qm(np.column_stack([np.zeros(len(tr)),tr]),QR);q0=B.W@QR;qd=B.W@QD;l=np.linalg.norm(q0,axis=1)[:,None];q0/=l;qd/=l
    X=B.X;r0=q0[:,1:];Y=X+2*np.cross(r0,np.cross(r0,X)+q0[:,:1]*X);t_=2*(q0[:,:1]*qd[:,1:]-qd[:,:1]*r0+np.cross(r0,qd[:,1:]));Y=Y+t_
    Z=B.smooth(Y);Z=Z+np.einsum('nij,nj->ni',B.frames(Z),B.dl)
    hnd=B.W[:,[i for i,b in enumerate(B.bn) if b.startswith(('finger','metac','wrist','toe','head'))]].sum(1)[:,None];Y=Y*hnd+Z*(1-hnd)
    for sd,q,c in(('L',1,'l-'),('R',-1,'r-')):
        el_=ang_(P['e'+sd]-P['s'+sd],-T[:,1]);k=min(1,max(0,(el_-75)/90))
        if k>0:
            a0=J[c+'shoulder']+v3(q*.005,-.105,0);d=(B.X-a0)/[.075,.105,.12];u=np.exp(-(d*d).sum(1));Y=Y-(u*k*q*PIT)[:,None]*T[:,0]
    for p0_,sg,it in soft:      # calmer surface inside a deep fold: (point on the resting body, radius, rounds)
        w_=np.minimum(1,1.6*np.exp(-((B.X-np.asarray(p0_))**2).sum(1)/sg**2))[:,None]
        for _ in range(it):Y=Y*(1-.5*w_)+.5*w_*(B.A@Y)
    if belly:      # breathing: the belly moves out (metres), chest almost still
        z0=B.X[:,2];m_=np.exp(-(B.X[:,0]/.115)**2-((B.X[:,1]-H0[1]-.155)/.105)**2)*np.clip((z0-H0[2]+.01)/.07,0,1);Y=Y+(m_*belly)[:,None]*C[:,2]
    if press:      # lying: the low back is pressed to the floor; press=(x from, x to)
        x0,x1=press;m_=np.abs(Y[:,2])<.12;xs=np.linspace(x0,x1,17);g_=np.array([max(0,Y[m_&(np.abs(Y[:,0]-x)<.03),1].min()-.003) for x in xs])
        for _ in range(2):g_=np.convolve(np.pad(g_,1),[.25,.5,.25],'valid')
        Y[:,1]-=np.interp(Y[:,0],xs,g_,0,0)*np.exp(-(np.maximum(Y[:,1]-.03,0)/.13)**2)
    return B.S2@(B.S1@Y),P
