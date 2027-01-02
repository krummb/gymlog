"""All surface muscle groups on the body. Limbs: (t along the bone, degrees round it: 0 front, 90 outside, 180 back, 270 inside).
Trunk: (degrees round the trunk 0 front .. 180 back, height 0 hip .. 1 shoulder)."""
from skin import *
UL=dict(
 rf=[(.06,14),(.18,28),(.45,30),(.72,17),(.86,4),(.80,-10),(.55,-14),(.25,-4)],
 vl=[(.12,52),(.22,38),(.50,38),(.76,24),(.90,24),(.93,40),(.84,66),(.60,88),(.30,90),(.14,72)],
 vm=[(.44,-24),(.62,-18),(.82,-12),(.92,-18),(.96,-44),(.86,-70),(.66,-60),(.48,-40)],
 add=[(.02,-14),(.12,-4),(.26,-16),(.46,-48),(.62,-78),(.78,-106),(.72,-117),(.50,-122),(.28,-128),(.08,-118)],
 bf=[(.14,177),(.13,122),(.36,98),(.68,106),(.92,116),(1.0,128),(.94,142),(.80,158),(.60,176)],
 semi=[(.14,183),(.60,183),(.80,202),(.95,222),(1.0,240),(.92,248),(.72,243),(.50,236),(.24,228),(.12,215)])
LL=dict(
 gl=[(.02,124),(.10,104),(.26,102),(.38,116),(.44,138),(.40,162),(.20,166),(.05,156)],
 gm=[(.03,178),(.20,171),(.44,172),(.56,192),(.55,226),(.38,258),(.13,260),(.02,232)],
 sol=[(.31,96),(.31,276),(.50,276),(.70,264),(.88,212),(.90,180),(.86,148),(.68,114),(.48,98)],
 ta=[(.05,30),(.10,50),(.30,55),(.50,48),(.72,28),(.90,4),(.86,-8),(.66,0),(.40,4),(.14,8)],
 per=[(.07,86),(.18,68),(.46,66),(.72,82),(.90,112),(.86,126),(.66,108),(.40,100),(.18,104)])
DEL=[(-.26,-25),(-.36,40),(-.36,100),(-.30,170),(.02,205),(.22,172),(.40,136),(.52,112),(.54,76),(.44,46),(.30,-4),(.14,-50),(-.04,-80),(-.20,-62)]
UA=dict(
 bi=[(.20,-6),(.32,36),(.60,42),(.84,18),(.95,0),(.86,-24),(.62,-54),(.34,-50)],
 bra=[(.48,66),(.62,48),(.86,24),(.98,34),(.92,66),(.72,84),(.56,86)],
 tla=[(.20,176),(.30,138),(.46,108),(.66,100),(.84,122),(.80,150),(.64,176),(.36,186)],
 tlo=[(.10,214),(.22,186),(.40,192),(.66,184),(.84,186),(.88,214),(.66,252),(.34,268),(.12,250)])
FA=dict(                                   # 0 palm side, 90 thumb side, 180 back of the hand
 brr=[(-.12,96),(.0,66),(.25,60),(.55,76),(.82,90),(.55,104),(.25,116),(.0,122)],
 flex=[(.02,30),(.10,58),(.30,50),(.60,48),(.88,20),(.88,-20),(.60,-48),(.30,-62),(.06,-52)],
 ext=[(.02,140),(.15,122),(.45,118),(.80,138),(.92,180),(.86,228),(.52,288),(.16,294),(.0,225)])
TR=dict(
 pec=[(3,.70),(3,1.02),(14,1.105),(42,1.10),(74,1.06),(92,.92),(76,.775),(44,.68),(18,.64)],
 ab1=[(1,.54),(1,.645),(14,.63),(30,.60),(34,.53),(18,.51)],
 ab2=[(1,.40),(1,.525),(18,.495),(35,.515),(36,.40),(18,.38)],
 ab3=[(1,.255),(1,.385),(18,.365),(36,.385),(35,.27),(18,.24)],
 ab4=[(1,-.12),(1,.24),(18,.225),(34,.25),(30,.10),(14,-.04)],
 ser1=[(48,.69),(62,.745),(92,.83),(94,.76),(68,.665)],ser2=[(45,.595),(60,.645),(92,.74),(94,.67),(66,.565)],ser3=[(43,.495),(58,.545),(92,.65),(94,.58),(64,.465)],
 obl=[(40,.475),(60,.44),(92,.555),(108,.47),(124,.33),(104,.288),(84,.285),(66,.245),(52,.12),(42,.02),(34,-.03),(39,.15),(40,.30)],
 lat=[(172,.05),(160,.17),(142,.25),(118,.43),(94,.58),(83,.74),(92,.83),(116,.76),(140,.71),(154,.62),(162,.46),(170,.26)],
 sca=[(150,.72),(156,.84),(138,.95),(114,.94),(102,.86),(118,.78)],
 trap=[(192,.20),(176,.30),(160,.53),(152,.76),(146,.91),(134,.98),(112,1.0),(98,1.045),(80,1.06),(66,1.075),(60,1.13),(76,1.22),(104,1.27),(130,1.34),(146,1.52),(190,1.60)],
 lum=[(178,.00),(170,.02),(161,.09),(163,.17),(172,.12),(178,.30)],
 glu=[(177,.10),(164,.15),(140,.10),(116,.02),(106,-.10),(114,-.22),(140,-.28),(168,-.26),(177,-.16)],
 gme=[(152,.16),(138,.235),(112,.268),(84,.265),(69,.225),(75,.13),(87,.04),(96,-.03),(106,-.03),(126,.06)],
 tfl=[(54,.195),(68,.21),(77,.10),(84,-.04),(83,-.13),(73,-.12),(65,.02),(57,.12)])
ERE=[(178,.01),(160,.04),(143,.20),(145,.48),(156,.78),(177,.97)]
RHO=[(192,1.09),(192,.84),(152,.67),(141,.72),(141,.96),(160,1.05)]
OV=('ere','rho','hf','rft')          # drawn only when a picture highlights them, on top of what covers them
# picture highlight name -> groups
SETS=dict(ltrap=['tl'],ham=['bf','semi'],quad=['rf','vl','vm'],calf=['gl','gm','sol'],glute=['glu'],gmed=['gme'],delt=['da','dl'],fdelt=['da'],rdelt=['dp'],tri=['tla','tlo'],bi=['bi'],pec=['pu','pl'],upec=['pu'],abs=['ab1','ab2','ab3','ab4'],obl=['obl'],lat=['lat'],rhom=['rho','tm'],infra=['sca'],trap=['tu','tm','tl'],flex=['flex'],ext=['ext'],erec=['ere'],add=['add'],tib=['ta'],hipf=['hf','rft'],neck=['scm'])
GROW=.0030
def band(X,P,w):
    """signed distance to a strip of half width w (list) along the 3-D points P, and the side offset"""
    P=np.array(P);best=np.full(len(X),9.);W_=np.zeros(len(X));S=np.zeros(len(X))
    for i in range(len(P)-1):
        e=P[i+1]-P[i];u=np.clip((X-P[i])@e/(e@e),0,1);r=X-P[i]-u[:,None]*e;d=np.linalg.norm(r,axis=1);m=d<best;best=np.where(m,d,best);W_=np.where(m,w[i]+(w[i+1]-w[i])*u,W_)
        n=nz(np.cross(e,NB(X,(P[i]+P[i+1])/2)));S=np.where(m,r@n,S)
    return W_-best,S
def NB(X,p):
    """outward direction of the surface near p"""
    return NRM[0][np.argmin(((X-p)**2).sum(1))]
NRM=[None]
def evn(P):
    for _ in range(6):P[1:-1]=.5*P[1:-1]+.25*(P[2:]+P[:-2])
    return P
def smooth_path(P,k=2):
    P=np.array(P)
    for _ in range(k):P=np.vstack([P[:1],np.stack([.75*P[:-1]+.25*P[1:],.25*P[:-1]+.75*P[1:]],1).reshape(-1,3)[1:-1],P[-1:]])
    return P
def build(B):
    SI={};LN={}
    X=B.S2@(B.S1@B.X);NRM[0]=normals(X,B.Q);J=B.J;bn=B.bn;W=B.S2@(B.S1@B.W);o_={}
    grp=lambda *p:W[:,[k for k,b in enumerate(bn) if b.startswith(p)]].sum(1)
    hy=(J['l-upper-leg']+J['r-upper-leg'])/2;sy=(J['l-shoulder']+J['r-shoulder'])/2;H=sy[1]-hy[1];arm=grp('upperarm','lowerarm','wrist','finger','metac');hand=grp('wrist','finger','metac');foot=grp('foot','toe');head=grp('head')
    for sd,q,c in(('L',1,'l-'),('R',-1,'r-')):
        def limb(a,b,f,o,P,R0,ok):
            d=b-a;L=np.linalg.norm(d);d=d/L;f=nz(f-d*(f@d));o_=np.cross(d,f);o_=o_*np.sign(o_@o)
            w=X-a;t=w@d;th=np.degrees(np.arctan2(w@o_,w@f));res={}
            for m,p in P.items():
                p=rnd(p,3);best=np.full(len(X),-9.)
                for sh in(-360,0,360):best=np.maximum(best,polyd(np.column_stack([t,np.radians(th+sh)*R0]),p*[L,math.pi/180*R0]))
                res[m]=np.minimum(best,ok)
            return res,t/L,np.where(th<-100,th+360,th)
        side=(X[:,0]*q+.004)*2;trunk=np.minimum(side,(.70-arm)*.3)
        r,tt,_=limb(J[c+'upper-leg'],J[c+'knee'],v3(0,0,1),v3(q,0,0),UL,.058,trunk);o_.update({m+sd:v for m,v in r.items()})
        def at(t0,deg):      # skin point on the thigh
            a,b=J[c+'upper-leg'],J[c+'knee'];d=b-a;L=np.linalg.norm(d);d=d/L;f=nz(v3(0,0,1)-d*d[2]);o1=np.cross(d,f);o1*=np.sign(o1[0]*q);w=X-a;tx=w@d/L;ang=np.degrees(np.arctan2(w@o1,w@f));m=(side>-.02)&(arm<.3)
            return X[np.argmin(np.where(m,((tx-t0)*L)**2+(np.radians((ang-deg+180)%360-180)*.07)**2,9))]
        def on_(x,y,z=None):  # skin point on the front (or z side) of the trunk
            m=(arm<.3)&(X[:,2]>0);return X[np.argmin(np.where(m,(X[:,0]-q*x)**2+(X[:,1]-y)**2,9))]
        snap=lambda P:evn(np.array([X[np.argmin(((X-p)**2).sum(1))] for p in P]))
        tk=np.array([.07,.15,.24,.35,.46,.58,.69,.80,.90,1.0]);dk=np.interp(tk,[.07,.24,.46,.69,.88,1.0],[18,-20,-56,-82,-98,-102]);Ps=snap(smooth_path([on_(.122,1.095),on_(.112,1.045)]+[at(a_,b_) for a_,b_ in zip(tk,dk)]));o_['sart'+sd],SI['sart'+sd]=band(X,Ps,[.0195]*len(Ps));o_['sart'+sd]=np.minimum(o_['sart'+sd],trunk)
        o_['add'+sd]=np.minimum(o_['add'+sd],-o_['sart'+sd])
        Ph=snap(smooth_path([on_(.098,1.085),on_(.090,1.03),on_(.078,.975),at(.12,-30),at(.20,-46)]));o_['hf'+sd],SI['hf'+sd]=band(X,Ph,list(np.linspace(.027,.017,len(Ph))));o_['hf'+sd]=np.minimum(o_['hf'+sd],trunk)
        o_['rft'+sd]=np.minimum(o_['rf'+sd],(.40-tt)*.45)
        me=X[np.argmin(((X-(J['head']+v3(q*.078,.004,-.030)))**2).sum(1))];Pn=snap(smooth_path([me,X[np.argmin(((X-v3(q*.058,1.60,.045))**2).sum(1))],on_(.022,1.512)]));o_['scm'+sd],SI['scm'+sd]=band(X,Pn,list(np.linspace(.0165,.0135,len(Pn))));o_['scm'+sd]=np.minimum(o_['scm'+sd],side)
        r,_,_=limb(J[c+'knee'],J[c+'ankle'],v3(0,0,1),v3(q,0,0),LL,.045,np.minimum(trunk,(.4-foot)*.1));r['sol']=np.minimum(r['sol'],np.minimum(-r['gl']-.002,-r['gm']-.002));o_.update({m+sd:v for m,v in r.items()})
        ua=np.minimum(side,(grp('upperarm01.'+sd,'upperarm02.'+sd,'shoulder01.'+sd,'clavicle.'+sd)-.03)*.6);a,b=J[c+'shoulder'],J[c+'elbow'];d=nz(b-a);o=nz(v3(q*.6,.8,0)-d*(d@v3(q*.6,.8,0)));f=np.cross(d,o)*q
        r,t,th=limb(a,b,f,o,{**UA,'de':DEL},.042,ua);de=r.pop('de');g=lambda a:np.radians(a)*.042
        a2,b2=np.array([.128,1.525]),np.array([.176,1.345]);e2=b2-a2;ln_=(e2[0]*(X[:,1]-a2[1])-e2[1]*(X[:,0]*q-a2[0]))/np.linalg.norm(e2);lnf=np.maximum(ln_,(.012-X[:,2])*1.2);LN[sd]=lnf;de=np.minimum(np.maximum(de,np.minimum(np.minimum(lnf,(.050-np.abs(t*.276-.02))*1.),(X[:,2]-.02)*2)),lnf)
        w=t*0+1;r['da']=np.minimum(de,g(48-th+t*30));r['dl']=np.minimum(de,np.minimum(g(th-48-t*30),g(128-th-t*50)));r['dp']=np.minimum(de,g(th-128+t*50));o_.update({m+sd:v for m,v in r.items()})
        a,b=J[c+'elbow'],J[c+'hand'];hc=nz(J[c+'finger-3-1']-b);sp_=J[c+'finger-2-1']-J[c+'finger-5-1'];p0=nz(np.cross(sp_,hc));z=J[c+'finger-3-4']-J[c+'finger-3-1'];p0=p0*np.sign(p0@(z-hc*(z@hc)))
        r,_,_=limb(a,b,p0,sp_,FA,.036,np.minimum(side,np.minimum((arm-.6)*.1,(.35-hand)*.1)));o_.update({m+sd:v for m,v in r.items()})
        zc=(hy[2]+sy[2])/2-.005;yh=(X[:,1]-hy[1])/H;th=np.degrees(np.arctan2(X[:,0]*q,X[:,2]-zc));k=np.array([math.pi/180*.125,H]);tr=np.minimum(trunk,(.35-head)*.1)
        for m,p in{**TR,'ere':ERE,'rho':RHO}.items():o_[m+sd]=np.minimum(polyd(np.column_stack([th,yh])*k,rnd(p,3)*k),tr+(9 if m[:2]=='ab' or m in('pec','trap','glu','lum','ere','lat') else 0)*0+.004*(m[:2]=='ab'))
        T=o_.pop('trap'+sd);k_=.125*math.pi/180;U=(180-th)/75;um=(yh-(1.08-.05*U))*H*.95;ml=(yh-(.84+.15*U))*H*.9
        o_['tu'+sd]=np.minimum(T,um);o_['tm'+sd]=np.minimum(T,np.minimum(-um,ml));o_['tl'+sd]=np.minimum(T,-ml)
        for m in('lat','sca'):o_[m+sd]=np.minimum(o_[m+sd],-T)
        T=np.minimum(o_.pop('pec'+sd),np.minimum(-LN[sd],(.85-arm)*.4));cu=(yh-(.965-.055*th/70))*H*.95;o_['pu'+sd]=np.minimum(T,cu);o_['pl'+sd]=np.minimum(T,-cu)
        o_['gme'+sd]=np.minimum(o_['gme'+sd],-o_['tfl'+sd])
    a,b=np.concatenate([np.column_stack([B.Q[:,i],B.Q[:,(i+1)%4]]) for i in range(4)]).T;n=len(X);A=sp.csr_matrix((np.ones(2*len(a)),(np.r_[a,b],np.r_[b,a])),shape=(n,n));A=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    ks=list(o_);V_=np.clip(np.array([o_[k] for k in ks]).T,-.05,.05)
    for _ in range(26):V_=.4*V_+.6*(A@V_)
    B.FA=A;B.SI=SI;return {k:(V_[:,i]+GROW+.0025*(k[:2]=='ab')).astype('f4') for i,k in enumerate(ks)}
FAM={**{k:'pec' for k in('pu','pl')},**{k:'del' for k in('da','dl','dp')},**{k:'trap' for k in('tu','tm','tl')},**{k:'abs' for k in('ab1','ab2','ab3','ab4')},**{k:'tri' for k in('tla','tlo')},**{k:'vas' for k in('bf','semi')},**{k:'ser' for k in('ser1','ser2','ser3')}}      # parts of one muscle: no real border between them
def field(D,hi):
    """edge distance to the nearest groove, and signed main/helper areas"""
    own={1:[],2:[]}
    for (m,sd),lv in hi.items():own[lv]+=[g+s for g in SETS[m] for s in(sd or 'LR')]
    use=[k for k in D if k[:-1] not in OV or k in own[1]+own[2]];A=np.array([D[k] for k in use])
    for i,k in enumerate(use):
        if k[:-1] in OV:      # shown on top of what covers it
            for j in range(len(use)):
                if use[j][:-1] not in OV:A[j]=np.minimum(A[j],-A[i])
    s=np.sort(A,0);e=np.minimum(s[-1],s[-1]-s[-2]);top=lambda ks:A[[use.index(k) for k in ks]].max(0) if ks else np.full(A.shape[1],-.05)
    def area(ks):
        rest=[k for k in use if k not in ks];return np.clip(np.minimum(top(ks),top(ks)-top(rest)),-.05,.05)
    fam={}
    for i,k in enumerate(use):fam.setdefault(FAM.get(k[:-1],k[:-1])+k[-1],[]).append(i)
    F_=np.array([A[i].max(0)+(.0022 if len(i)>1 else 0) for i in fam.values()]);s=np.sort(F_,0);ef=np.minimum(s[-1],s[-1]-s[-2])
    return ef,e,area(own[1]),area(own[2])

def relief(e,G=.0004,U=.0024):
    """muscles lie flat: a shallow dip at the border, a long soft rise to the belly"""
    x=np.clip((e+.004)/.032,0,1);return -G*np.exp(-(e/.006)**2)+U*x*x*(3-2*x)
# strands: 'a' along the limb (value = pennation), ('p',t,deg / point) fan out from a point, ('l',degrees) straight at an angle on the trunk
def strands(B,D):
    """one number per vertex that is constant along a muscle strand"""
    X=B.S2@(B.S1@B.X);J=B.J;hy=(J['l-upper-leg']+J['r-upper-leg'])/2;sy=(J['l-shoulder']+J['r-shoulder'])/2;H=sy[1]-hy[1];ks=[k for k in D if k[:-1] not in OV];own=np.argmax(np.array([D[k] for k in ks]),0);S=np.zeros(len(X));zc=(hy[2]+sy[2])/2
    for i,k in enumerate(ks):
        I=own==i;P=X[I]
        if not len(P):continue
        g,sd=k[:-1],k[-1];q=1 if sd=='L' else -1;c='l-' if sd=='L' else 'r-';ph=.37*(sum(map(ord,FAM.get(g,g)))%17)
        limb=UL if g in UL else LL if g in LL else FA if g in FA else UA if g in UA else None
        if limb is not None:
            a,b={id(UL):('upper-leg','knee'),id(LL):('knee','ankle'),id(FA):('elbow','hand'),id(UA):('shoulder','elbow')}[id(limb)];a,b=J[c+a],J[c+b];d=nz(b-a);L=np.linalg.norm(b-a);w=P-a;t=w@d;r=w-t[:,None]*d
            mid=nz(r.mean(0));o=np.cross(d,mid);u=np.arctan2(r@o,r@mid)*{id(UL):.062,id(LL):.045,id(FA):.036,id(UA):.042}[id(limb)]
            z=(t-t.mean())/max(np.ptp(t)/2,1e-6);wd=1/np.sqrt(np.clip(1.12-z*z,.2,2));s=u*wd                                  # strands gather toward both tendons
            pen={'rf':.0,'vl':-.42,'vm':.55,'gl':.15,'gm':-.15,'ta':.2,'per':.15,'add':.5}.get(g,0);s=s+q*pen*(t-t.mean())
        elif g in('da','dl','dp'):
            a,b=J[c+'shoulder'],J[c+'elbow'];p=a+(b-a)*.62;v_=P-p;d=nz(a-p);up=nz(v3(0,0,1)-d*d[2]);sd2=np.cross(d,up);s=np.arctan2(v_@up,np.hypot(v_@d,v_@sd2))*.13
        else:
            x=P[:,0]*q;y=P[:,1];th=np.arctan2(P[:,0]*q,P[:,2]-zc)*.125;yh=(y-hy[1])
            fan=lambda deg,h,R:np.arctan2(yh-h*H,th-math.radians(deg)*.125)*R
            if g in('sart','scm'):s=B.SI[k][I]
            elif g in('pu','pl'):s=np.arctan2(yh-.90*H,math.radians(98)*.125-th)*.14+.031
            elif g=='lat':s=fan(84,.98,.24)
            elif g in('tu','tm','tl'):s=fan(92,1.03,.16)
            elif g=='sca':s=fan(86,.93,.12)
            elif g=='gme':s=fan(98,-.14,.13)
            elif g[:2]=='ab':s=th
            else:
                an=math.radians({'obl':45,'glu':38,'tfl':84,'lum':80}.get(g,25));s=-math.sin(an)*th+math.cos(an)*yh
        S[I]=s+ph
    th=np.arctan2(X[:,0],X[:,2]-zc)*.125;yh=X[:,1]-hy[1];OF={}
    for sd,q in(('L',1),('R',-1)):OF['ere'+sd]=np.arctan2(X[:,0]*q,X[:,2]-zc)*.125;a=math.radians(38);OF['rho'+sd]=-math.sin(a)*OF['ere'+sd]+math.cos(a)*yh;OF['hf'+sd]=B.SI['hf'+sd]
    return S,OF
