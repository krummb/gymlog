"""All surface muscle groups on the body. Limbs: (t along the bone, degrees round it: 0 front, 90 outside, 180 back, 270 inside).
Trunk: (degrees round the trunk 0 front .. 180 back, height 0 hip .. 1 shoulder)."""
from skin import *
UL=dict(
 rf=[(.06,14),(.18,28),(.45,30),(.72,17),(.86,4),(.80,-10),(.55,-14),(.25,-4)],
 vl=[(.12,52),(.22,38),(.50,38),(.76,24),(.90,24),(.93,40),(.84,66),(.60,88),(.30,90),(.14,72)],
 vm=[(.44,-24),(.62,-18),(.82,-12),(.92,-18),(.96,-44),(.86,-70),(.66,-60),(.48,-40)],
 sart=[(.02,34),(.08,28),(.26,-10),(.48,-46),(.70,-74),(.90,-92),(.98,-96),(.90,-104),(.68,-90),(.44,-66),(.22,-32),(.05,8)],
 add=[(.05,-38),(.22,-36),(.42,-70),(.62,-96),(.56,-110),(.30,-124),(.09,-116)],
 bf=[(.14,177),(.13,122),(.36,98),(.68,106),(.92,116),(1.0,128),(.94,142),(.80,158),(.60,176)],
 semi=[(.14,183),(.60,183),(.80,202),(.95,222),(1.0,240),(.92,252),(.60,254),(.24,240),(.12,220)])
LL=dict(
 gl=[(.02,124),(.10,104),(.26,102),(.38,116),(.44,138),(.40,162),(.20,166),(.05,156)],
 gm=[(.03,178),(.20,171),(.44,172),(.56,192),(.55,226),(.38,258),(.13,260),(.02,232)],
 sol=[(.34,94),(.50,108),(.60,150),(.62,190),(.64,225),(.56,258),(.68,262),(.88,212),(.90,180),(.86,148),(.66,108)],
 ta=[(.07,26),(.18,42),(.45,40),(.74,16),(.90,-6),(.80,-6),(.50,6),(.18,6)],
 per=[(.08,58),(.18,50),(.46,48),(.78,40),(.92,86),(.70,96),(.40,88),(.18,92)])
DEL=[(-.26,-25),(-.36,40),(-.36,100),(-.30,170),(.02,205),(.22,170),(.40,125),(.54,92),(.44,55),(.30,0),(.14,-50),(-.04,-80),(-.20,-62)]
UA=dict(
 bi=[(.20,-6),(.32,36),(.60,42),(.84,18),(.95,0),(.86,-24),(.62,-54),(.34,-50)],
 bra=[(.48,66),(.62,48),(.86,24),(.98,34),(.92,66),(.72,84),(.56,86)],
 tla=[(.20,176),(.30,138),(.46,108),(.66,100),(.84,122),(.80,150),(.64,176),(.36,186)],
 tlo=[(.10,214),(.22,186),(.40,192),(.66,184),(.84,186),(.88,214),(.66,252),(.34,268),(.12,250)])
FA=dict(                                   # 0 palm side, 90 thumb side, 180 back of the hand
 brr=[(-.12,96),(.0,66),(.25,60),(.55,76),(.82,90),(.55,104),(.25,116),(.0,122)],
 flex=[(.02,30),(.10,58),(.30,50),(.60,48),(.88,20),(.88,-20),(.60,-56),(.30,-76),(.06,-60)],
 ext=[(.02,140),(.15,122),(.45,118),(.80,140),(.90,180),(.80,215),(.45,262),(.12,268),(.02,210)])
TR=dict(
 pec=[(3,.70),(3,.98),(16,1.05),(40,1.05),(62,.99),(72,.90),(64,.78),(44,.68),(18,.64)],
 ab1=[(1,.54),(1,.645),(14,.63),(30,.60),(34,.53),(18,.51)],
 ab2=[(1,.40),(1,.525),(18,.495),(35,.515),(36,.40),(18,.38)],
 ab3=[(1,.255),(1,.385),(18,.365),(36,.385),(35,.27),(18,.24)],
 ab4=[(1,-.12),(1,.24),(18,.225),(34,.25),(30,.10),(14,-.04)],
 ser1=[(56,.70),(66,.76),(84,.74),(80,.66),(66,.64)],ser2=[(50,.61),(66,.635),(86,.65),(82,.56),(66,.54)],ser3=[(46,.51),(66,.535),(88,.55),(84,.46),(64,.44)],
 obl=[(41,.50),(62,.43),(86,.44),(108,.36),(122,.24),(104,.17),(84,.19),(62,.12),(42,.02),(34,-.03),(39,.15),(40,.30)],
 lat=[(172,.05),(160,.17),(142,.25),(118,.43),(96,.58),(90,.74),(99,.82),(116,.75),(140,.70),(154,.60),(160,.44),(168,.24)],
 sca=[(150,.72),(156,.84),(138,.95),(114,.94),(102,.86),(118,.78)],
 trap=[(181,.10),(171,.30),(163,.52),(157,.76),(156,.88),(138,.98),(112,1.0),(98,1.06),(104,1.13),(128,1.16),(140,1.28),(146,1.50),(179,1.56)],
 lum=[(178,.00),(170,.02),(161,.09),(163,.17),(172,.12),(178,.30)],
 glu=[(177,.10),(164,.15),(140,.10),(116,.02),(106,-.10),(114,-.22),(140,-.28),(168,-.26),(177,-.16)],
 gme=[(150,.155),(126,.215),(100,.215),(88,.14),(94,.02),(104,-.03),(124,.045)],
 tfl=[(84,.18),(72,.16),(58,.04),(62,-.12),(80,-.24),(94,-.12),(86,.04)])
ERE=[(178,.01),(160,.04),(143,.20),(145,.48),(156,.78),(177,.97)]
# picture highlight name -> groups
SETS=dict(ham=['bf','semi'],quad=['rf','vl','vm'],calf=['gl','gm','sol'],glute=['glu'],gmed=['gme'],delt=['da','dl','dp'],rdelt=['dp'],tri=['tla','tlo'],bi=['bi'],pec=['pec'],abs=['ab1','ab2','ab3','ab4'],obl=['obl'],lat=['lat'],rhom=['sca','trap'],flex=['flex'],ext=['ext'],erec=['ere'],add=['add'],tib=['ta'])
GROW=.0030
def build(B):
    X=B.S2@(B.S1@B.X);J=B.J;bn=B.bn;W=B.S2@(B.S1@B.W);o_={}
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
        r,_,_=limb(J[c+'upper-leg'],J[c+'knee'],v3(0,0,1),v3(q,0,0),UL,.058,trunk);o_.update({m+sd:v for m,v in r.items()})
        r,_,_=limb(J[c+'knee'],J[c+'ankle'],v3(0,0,1),v3(q,0,0),LL,.045,np.minimum(trunk,(.4-foot)*.1));o_.update({m+sd:v for m,v in r.items()})
        ua=np.minimum(side,(grp('upperarm01.'+sd,'upperarm02.'+sd,'shoulder01.'+sd,'clavicle.'+sd)-.10)*.25);a,b=J[c+'shoulder'],J[c+'elbow'];d=nz(b-a);o=nz(v3(q*.6,.8,0)-d*(d@v3(q*.6,.8,0)));f=np.cross(d,o)*q
        r,t,th=limb(a,b,f,o,{**UA,'de':DEL},.042,ua);de=r.pop('de');g=lambda a:np.radians(a)*.042
        w=t*0+1;r['da']=np.minimum(de,g(48-th+t*30));r['dl']=np.minimum(de,np.minimum(g(th-48-t*30),g(128-th-t*50)));r['dp']=np.minimum(de,g(th-128+t*50));o_.update({m+sd:v for m,v in r.items()})
        a,b=J[c+'elbow'],J[c+'hand'];hc=nz(J[c+'finger-3-1']-b);sp_=J[c+'finger-2-1']-J[c+'finger-5-1'];p0=nz(np.cross(sp_,hc));z=J[c+'finger-3-4']-J[c+'finger-3-1'];p0=p0*np.sign(p0@(z-hc*(z@hc)))
        r,_,_=limb(a,b,p0,sp_,FA,.036,np.minimum(side,np.minimum((arm-.6)*.1,(.35-hand)*.1)));o_.update({m+sd:v for m,v in r.items()})
        zc=(hy[2]+sy[2])/2-.005;yh=(X[:,1]-hy[1])/H;th=np.degrees(np.arctan2(X[:,0]*q,X[:,2]-zc));k=np.array([math.pi/180*.125,H]);tr=np.minimum(trunk,(.35-head)*.1)
        for m,p in{**TR,'ere':ERE}.items():o_[m+sd]=np.minimum(polyd(np.column_stack([th,yh])*k,rnd(p,3)*k),tr+(9 if m[:2]=='ab' or m in('pec','trap','glu','lum','ere','lat') else 0)*0+.004*(m[:2]=='ab'))
    a,b=np.concatenate([np.column_stack([B.Q[:,i],B.Q[:,(i+1)%4]]) for i in range(4)]).T;n=len(X);A=sp.csr_matrix((np.ones(2*len(a)),(np.r_[a,b],np.r_[b,a])),shape=(n,n));A=sp.diags(1/np.asarray(A.sum(1)).ravel())@A
    ks=list(o_);V_=np.clip(np.array([o_[k] for k in ks]).T,-.05,.05)
    for _ in range(26):V_=.4*V_+.6*(A@V_)
    B.FA=A;return {k:(V_[:,i]+GROW+.0025*(k[:2]=='ab')).astype('f4') for i,k in enumerate(ks)}
def field(D,hi):
    """edge distance to the nearest groove, and signed main/helper areas"""
    own={1:[],2:[]}
    for (m,sd),lv in hi.items():own[lv]+=[g+s for g in SETS[m] for s in(sd or 'LR')]
    use=[k for k in D if k[:-1]!='ere' or k in own[1]+own[2]];A=np.array([D[k] for k in use])
    for i,k in enumerate(use):
        if k[:-1]=='ere':      # shown on top of what covers it
            for j in range(len(use)):
                if use[j][:-1]!='ere':A[j]=np.minimum(A[j],-A[i])
    s=np.sort(A,0);e=np.minimum(s[-1],s[-1]-s[-2]);top=lambda ks:A[[use.index(k) for k in ks]].max(0) if ks else np.full(A.shape[1],-.05)
    def area(ks):
        rest=[k for k in use if k not in ks];return np.clip(np.minimum(top(ks),top(ks)-top(rest)),-.05,.05)
    return e,area(own[1]),area(own[2])

def relief(e,G=.0012,U=.0026):
    """muscles lie flat: a shallow dip at the border, a long soft rise to the belly"""
    x=np.clip(e/.022,0,1);return -G*np.exp(-(e/.006)**2)+U*x*x*(3-2*x)
# strands: 'a' along the limb (value = pennation), ('p',t,deg / point) fan out from a point, ('l',degrees) straight at an angle on the trunk
def strands(B,D):
    """one number per vertex that is constant along a muscle strand"""
    X=B.S2@(B.S1@B.X);J=B.J;hy=(J['l-upper-leg']+J['r-upper-leg'])/2;sy=(J['l-shoulder']+J['r-shoulder'])/2;H=sy[1]-hy[1];ks=[k for k in D if k[:-1]!='ere'];own=np.argmax(np.array([D[k] for k in ks]),0);S=np.zeros(len(X));zc=(hy[2]+sy[2])/2
    for i,k in enumerate(ks):
        I=own==i;P=X[I]
        if not len(P):continue
        g,sd=k[:-1],k[-1];q=1 if sd=='L' else -1;c='l-' if sd=='L' else 'r-';ph=.37*(sum(map(ord,g))%17)
        limb=UL if g in UL else LL if g in LL else FA if g in FA else UA if g in UA else None
        if limb is not None:
            a,b={id(UL):('upper-leg','knee'),id(LL):('knee','ankle'),id(FA):('elbow','hand'),id(UA):('shoulder','elbow')}[id(limb)];a,b=J[c+a],J[c+b];d=nz(b-a);L=np.linalg.norm(b-a);w=P-a;t=w@d;r=w-t[:,None]*d
            mid=nz(r.mean(0));o=np.cross(d,mid);u=np.arctan2(r@o,r@mid)*{id(UL):.062,id(LL):.045,id(FA):.036,id(UA):.042}[id(limb)]
            z=(t-t.mean())/max(np.ptp(t)/2,1e-6);wd=1/np.sqrt(np.clip(1.12-z*z,.2,2));s=u*wd                                  # strands gather toward both tendons
            pen={'rf':.0,'vl':-.42,'vm':.55,'gl':.15,'gm':-.15,'ta':.2,'per':.15,'add':.5}.get(g,0);s=s+pen*(t-t.mean())*(1 if g not in('vl','vm') else 1)
        elif g in('da','dl','dp'):
            a,b=J[c+'shoulder'],J[c+'elbow'];p=a+(b-a)*.62;v_=P-p;d=nz(a-p);up=nz(v3(0,0,1)-d*d[2]);sd2=np.cross(d,up);s=np.arctan2(v_@up,np.hypot(v_@d,v_@sd2))*.13
        else:
            x=P[:,0]*q;y=P[:,1];th=np.arctan2(P[:,0]*q,P[:,2]-zc)*.125;yh=(y-hy[1])
            fan=lambda deg,h,R:np.arctan2(yh-h*H,th-math.radians(deg)*.125)*R
            if g=='pec':s=np.arctan2(yh-.90*H,math.radians(98)*.125-th)*.14+.017
            elif g=='lat':s=fan(84,.98,.24)
            elif g=='trap':s=fan(92,1.03,.16)
            elif g=='sca':s=fan(86,.93,.12)
            elif g=='gme':s=fan(98,-.14,.13)
            elif g[:2]=='ab':s=th
            else:
                an=math.radians({'obl':-52,'glu':38,'tfl':84,'lum':80}.get(g,-28));s=-math.sin(an)*th+math.cos(an)*yh
        S[I]=s+ph
    return S
