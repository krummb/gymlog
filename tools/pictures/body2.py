import numpy as np,subprocess,math
v=lambda *a:np.array(a,float)
nz=lambda a:a/np.linalg.norm(a)
class S:
    def __init__(s):s.p=[]
    def add(s,t,mat,k,w,a,b=(0,0,0),r=(0,0,0),X=(1,0,0),Y=(0,1,0)):
        s.p.append([t,mat,k,w[0],w[1],*a,*b,0,0,0,*r,*X,*Y])
    def cone(s,a,b,r1,r2,k=.025,w=(0,0),mat=1):s.add(0,mat,k,w,a,b,(r1,r2,0))
    def ell(s,a,r,X,Y,k=.012,w=(0,0),mat=1):s.add(1,mat,k,w,a,(0,0,0),r,X,Y)
    def box(s,a,h,rd=.012,mat=2,X=(1,0,0),Y=(0,1,0)):s.add(2,mat,0,(0,0),a,(rd,0,0),h,X,Y)
def ik(a,b,l1,l2,pole):
    d=b-a;D=min(np.linalg.norm(d),(l1+l2)*.9995);u=nz(d);x=(l1*l1-l2*l2+D*D)/(2*D);h=math.sqrt(max(0,l1*l1-x*x))
    n=pole-u*pole.dot(u);n=nz(n);return a+u*x+n*h,n
def hand(s,wr,hd,pn,cu,q,sp=None,th=None):
    sd=-np.cross(hd,pn)*q;tips=[]   # sd = thumb side; sp = sideways angle per finger (little finger first)
    for o in(-.024,-.008,.008,.024):s.cone(wr+hd*.012+sd*o*.6,wr+hd*.088+sd*o,.0145,.0125,.006)
    for i,(o,l) in enumerate(((-.027,.8),(-.009,.95),(.009,1.),(.027,.92))):
        p=wr+hd*.092+sd*o;a=0;g=math.radians(sp[i]) if sp else 0;hf=hd*math.cos(g)+sd*math.sin(g)
        for L,r1,r2,k in((.044,.0115,.0105,1.),(.028,.0105,.0095,1.15),(.022,.0095,.008,.8)):
            a+=cu*math.radians(82)*k;e=p+(hf*math.cos(a)+pn*math.sin(a))*L*l;s.cone(p,e,r1,r2,.0015);p=e
        tips.append(p)
    a=wr+hd*.025+sd*.024+pn*.006;b=a+nz(hd*.7+sd*(.75-.5*cu)+pn*(.35+.5*cu))*.045;c=b+nz(hd*(.95-.2*cu)-sd*.5*cu+pn*.65*cu)*.036
    if th is not None:b=a+nz(hd*th[0]+sd*th[1]+pn*th[2])*.048;c=b+nz(hd*th[3]+sd*th[4]+pn*th[5])*.038
    s.cone(a,b,.017,.012,.006);s.cone(b,c,.012,.0095,.002);return tips+[c]
GR=lambda c,hd,pn:tuple(v(*c)-nz(v(*hd))*.088-nz(v(*pn))*.028)
def person(s,hip,up,fwd,legs,arms,hi={},look=None,headc=None,bend=0,twist=0):
    """legs: {'L':(ankle,pole,footdir)}, arms:{'L':(wrist,pole,handdir)}; hi: {('ham','R'):1 or 2}"""
    up=nz(up);fwd=nz(fwd-up*fwd.dot(up));lf=np.cross(up,fwd);J={}
    # spine: bend = total degrees forward (+ round, - arch) spread evenly over the lowest 50 cm; twist = degrees toward the left, mostly upper back
    B_=math.radians(bend);T_=math.radians(twist)
    def fr(y):
        f=B_*min(max(y,0),.5)/.5;u=up*math.cos(f)+fwd*math.sin(f);w=fwd*math.cos(f)-up*math.sin(f)
        t=T_*(.2*min(max(y,0)/.2,1)+.8*min(max(y-.2,0)/.22,1));return lf*math.cos(t)-w*math.sin(t),u,w*math.cos(t)+lf*math.sin(t)
    def ce(y):
        if abs(B_)<1e-6 or y<=0:return hip+up*y
        k=B_/.5;m=min(y,.5);p=hip+up*(math.sin(k*m)/k)+fwd*((1-math.cos(k*m))/k);return p+fr(.5)[1]*(y-m)
    def g(x,y,z):
        a,u,w=fr(y);return ce(y)+a*x+w*z
    ax=lambda y:fr(y)[:2]
    lc,uc,fc=fr(.465)
    W=lambda n,sd='':{1:(1,0),2:(0,1),0:(0,0)}[hi.get((n,sd),hi.get((n,''),0))]
    # ---- lean natural figure
    k1,k2=.009,.006
    s.ell(g(0,.045,0),(.120,.088,.082),*ax(.045),k1)                       # pelvis
    s.ell(g(0,.165,.004),(.098,.120,.070),*ax(.165),.014)                  # waist
    s.ell(g(0,.330,-.004),(.128,.150,.088),*ax(.33),.014)                  # rib cage
    s.cone(g(-.095,.440,-.012),g(.095,.440,-.012),.058,.058,.012)           # shoulder girdle
    s.cone(g(-.095,.455,.018),g(.095,.455,.018),.046,.046,.012)             # upper chest
    s.cone(g(-.055,.495,-.022),g(.055,.495,-.022),.044,.044,.012)           # base of the neck
    hu=look if look is not None else uc;hu=nz(hu);hf=nz(fc-hu*fc.dot(hu)) if abs(hu.dot(fc))<.95 else fc
    hc=g(0,.590,.012)+hu*.112+hf*.018
    if headc is not None:hc=v(*headc)
    hs=nz(np.cross(hu,hf))
    s.cone(g(0,.47,-.022),hc-hu*.055-hf*.014,.049,.044,.010)                # neck
    s.ell(hc+hu*.022-hf*.012,(.071,.083,.090),hs,hu,.006)                   # skull
    s.ell(hc-hu*.030+hf*.022,(.055,.070,.062),hs,hu,.006)                   # face
    s.ell(hc-hu*.083+hf*.050,(.025,.018,.024),hs,hu,.006)                   # chin
    for q in(-1,1):
        s.cone(hc-hu*.045-hf*.012+hs*q*.050,hc-hu*.084+hf*.040+hs*q*.018,.014,.012,.006)   # jaw
        s.ell(hc-hu*.012-hf*.012+hs*q*.070,(.008,.027,.016),hs,hu,.002)     # ear
        s.ell(hc-hu*.006+hf*.062+hs*q*.030,(.020,.011,.012),hs,hu,.005)     # brow and cheek
    s.cone(hc+hu*.002+hf*.080,hc-hu*.034+hf*.095,.007,.011,.004)            # nose
    s.ell(hc-hu*.056+hf*.078,(.021,.010,.009),hs,hu,.004)                   # mouth area
    J['head']=hc;J['hip']=hip;J['neck']=g(0,.5,0)
    if ('abs','') in hi:
        for q in(-1,1):s.cone(g(q*.032,.09,.052),g(q*.036,.31,.066),.034,.036,k2*.6,W('abs','L'))
    for sd,q in(('L',1),('R',-1)):
        s.cone(g(q*.026,.575,-.028),g(q*.135,.494,-.016),.032,.032,.010,W('trap',sd))
        s.cone(g(q*.022,.490,.050),g(q*.145,.503,.014),.009,.009,.006)      # collarbone
        s.cone(g(q*.040,.600,-.004),g(q*.016,.497,.052),.013,.011,.006,W('neckf',sd) if ('neckf','') in hi else (0,0))
        s.ell(g(q*.070,.408,.050),(.086,.066,.036),*ax(.408),.009,W('pec',sd))
        s.cone(g(q*.110,.430,.044),g(q*.150,.448,.014),.032,.028,.008,W('pec',sd))
        for y,r in((.125,.034),(.190,.034),(.250,.033)):s.ell(g(q*.030,y,.055+.10*(y-.125)),(.031,.036,.020),*ax(y),.007,W('abs',sd))
        s.cone(g(q*.078,.120,.018),g(q*.096,.285,.022),.036,.036,.009,W('obl',sd))
        s.cone(g(q*.128,.400,-.036),g(q*.062,.175,-.046),.044,.030,.009,W('lat',sd));s.cone(g(q*.132,.360,-.020),g(q*.100,.230,-.034),.034,.026,.009,W('lat',sd))
        if B_ or T_:
            for a_ in range(8):s.cone(g(q*.030,.05+.044*a_,-.054),g(q*.030,.094+.044*a_,-.054),.030,.030,.008 if a_==0 else .003,W('erec',sd))
        else:s.cone(g(q*.030,.05,-.050),g(q*.030,.40,-.056),.030,.030,.009,W('erec',sd))
        s.ell(g(q*.046,.405,-.062),(.036,.064,.026),*ax(.405),.009,W('rhom',sd))
        s.ell(g(q*.066,-.012,-.044),(.070,.088,.060),lf,up,.009,W('glute',sd))
        s.ell(g(q*.092,.066,-.014),(.044,.076,.058),lf,up,.009,W('gmed',sd))
        # leg
        an,pole,ft=legs[sd];h=g(q*.09,0,0);an=v(*an);kn,n=ik(h,an,.435,.425,v(*pole));J['h'+sd],J['k'+sd],J['a'+sd]=h,kn,an
        d=nz(kn-h);out=np.cross(n,d);out=out*(1 if out.dot(lf*q)>0 else -1) if abs(out.dot(lf*q))>.05 else np.cross(n,d);ou=nz(out)
        L=lambda t,f=0,o=0:h+(kn-h)*t+n*f+ou*o
        s.cone(h,kn,.064,.042,k1)
        s.cone(L(.10,.026,.004),L(.80,.022,0),.046,.030,k2,W('quad',sd))              # rectus
        s.cone(L(.22,.012,.036),L(.84,.016,.022),.040,.024,k2,W('quad',sd))           # outer quad
        s.cone(L(.50,.016,-.026),L(.88,.018,-.024),.028,.026,k2,W('quad',sd))         # inner teardrop
        s.cone(L(.12,-.026,.018),L(.92,-.026,.022),.046,.020,k2,W('ham',sd));s.cone(L(.12,-.028,-.018),L(.92,-.026,-.022),.044,.019,k2,W('ham',sd))
        s.cone(L(.04,.012,-.038),L(.66,.004,-.026),.046,.026,k2,W('add',sd))
        s.ell(kn+n*.026,(.025,.031,.021),nz(np.cross(d,n)),d,.005)                    # kneecap
        d2=nz(an-kn);n2=nz(n-d2*n.dot(d2));o2=np.cross(n2,d2);M=lambda t,f=0,o=0:kn+(an-kn)*t+n2*f+o2*o
        s.cone(kn,M(.45),.041,.034,k1);s.cone(M(.45),an,.034,.027,k1)
        for o in(.020,-.020):s.cone(M(.10,-.020,o),M(.34,-.026,o),.030,.034,k2,W('calf',sd));s.cone(M(.34,-.026,o),M(.66,-.012,o*.4),.033,.017,k2,W('calf',sd))
        s.cone(M(.10,.016,.010),M(.70,.010,.004),.028,.018,k2,W('tib',sd));s.cone(M(.62,-.020),an-n2*.026+d2*.02,.012,.011,.004)
        ft=nz(v(*ft));dn=nz(d2-ft*d2.dot(ft)) if abs(d2.dot(ft))<.97 else d2;sw=nz(np.cross(ft,dn))
        for o in(-1,1):s.ell(an+sw*o*.026,(.012,.016,.014),sw,dn,.004)                # ankle bones
        s.ell(an+dn*.050-ft*.036,(.031,.034,.036),sw,dn,k1)                           # heel
        s.cone(an+dn*.012+ft*.018,an+dn*.055+ft*.110,.030,.022,k1)                    # instep
        s.cone(an+dn*.062-ft*.02,an+dn*.062+ft*.12,.024,.021,k1)
        s.ell(an+dn*.064+ft*.118,(.044,.019,.040),sw,dn,k1)                           # ball
        s.ell(an+dn*.068+ft*.160,(.039,.014,.030),sw,dn,.005)                         # toes
        if ('hipf',sd) in hi:m_=h+fwd*.066+lf*q*.004;s.cone(g(q*.088,.085,.052),m_,.036,.042,.006,W('hipf',sd));s.cone(m_,L(.40,.046,.008),.042,.034,.006,W('hipf',sd))
        # arm
        wr,pole,hd=arms[sd][:3];pn=arms[sd][3] if len(arms[sd])>3 else None;cu=arms[sd][4] if len(arms[sd])>4 else .12;sh=g(q*.178,.462,-.008);wr=v(*wr);el,n=ik(sh,wr,.29,.26,v(*pole));J['s'+sd],J['e'+sd],J['w'+sd]=sh,el,wr
        u=nz(el-sh);b=-n;fr_=nz(fc-u*fc.dot(u)) if abs(u.dot(fc))<.93 else nz(np.cross(u,lc)*q);la=nz(np.cross(u,fr_));la=la*(1 if la.dot(lc*q)+.3*la.dot(uc)>0 else -1)
        s.cone(sh,el,.034,.028,k1)
        for a_,m_ in((la*.016,'delt'),(fr_*.020+la*.004,'delt'),(-fr_*.020+la*.004,'rdelt')):
            w_=W('delt',sd) if m_=='delt' else tuple(max(x,y) for x,y in zip(W('delt',sd),W('rdelt',sd)))
            s.cone(sh+a_+uc*.004,sh+u*.125+la*.014,.040,.018,k2,w_)
        s.cone(sh+u*.085+b*.018,sh+u*.200+b*.018,.026,.027,k2,W('bi',sd));s.cone(sh+u*.200+b*.018,sh+u*.262+b*.010,.027,.016,k2,W('bi',sd))
        s.cone(sh+u*.060-b*.018,sh+u*.170-b*.019,.028,.029,k2,W('tri',sd));s.cone(sh+u*.170-b*.019,sh+u*.268-b*.010,.029,.016,k2,W('tri',sd))
        s.ell(el-b*.014,(.016,.016,.016),lc,uc,.004)                                  # elbow
        hd=nz(v(*hd));fa=nz(wr-el);pn=v(*pn) if pn is not None else (-lc*q)
        pn=nz(pn-hd*pn.dot(hd)) if abs(nz(pn).dot(hd))<.97 else nz(np.cross(hd,uc));pf=nz(pn-fa*pn.dot(fa));sf=np.cross(fa,pf)
        s.cone(el,wr,.031,.022,k1)
        s.cone(el+fa*.012+pf*.012,el+fa*.085+pf*.014,.026,.029,k2,W('flex',sd));s.cone(el+fa*.085+pf*.014,el+fa*.190+pf*.006,.029,.017,k2,W('flex',sd))
        s.cone(el+fa*.012-pf*.012,el+fa*.080-pf*.014,.025,.027,k2,W('ext',sd));s.cone(el+fa*.080-pf*.014,el+fa*.185-pf*.006,.027,.017,k2,W('ext',sd))
        hand(s,wr,hd,pn,cu,q)
        J['f'+sd]=wr+hd*.16
    return J
def render(s,name,cam,n=1040):
    np.array(s.p,'<f4').tofile(f'out/{name}.pr')
    subprocess.run(['./rm',f'out/{name}.pr',f'out/{name}.buf',str(n),*map(str,cam)],check=True)
    return np.fromfile(f'out/{name}.buf','<f4').reshape(n,n,12)
def proj(p,cam):
    C=v(*cam[:3]);H=cam[3];y,t=math.radians(cam[4]),math.radians(cam[5])
    bk=v(math.sin(y)*math.cos(t),math.sin(t),math.cos(y)*math.cos(t));R=nz(np.cross(v(0,1,0),bk));U=np.cross(bk,R);d=v(*p)-C
    return (250+250*d.dot(R)/H,250-250*d.dot(U)/H)
# ---- poses -> (scene, joints)
def rdl(e=True):
    s=S()
    if e:
        hip=v(-.13,.92,0);up=v(.985,.17,0);fw=v(.17,-.985,0)
        sh=hip+nz(up)*.465
        J=person(s,hip,up,fw,{'R':((0,.085,.07),(1,0,0),(1,0,0)),'L':((-.98,.95,-.09),(0,-1,0),(-.25,-1,0))},{'L':((sh[0]+.0,.50,-.17),(-1,0,-.3),(0,-1,0)),'R':(tuple(hip+nz(up)*.20-nz(fw)*.155+v(0,0,.03)),(0,.3,1),(-1,-.1,-.5))},{('ham','R'):1,('glute','R'):1,('gmed','R'):2,('erec',''):2,('calf','R'):2},look=v(.85,.6,0))
        c=v(sh[0],.415,-.17);s.cone(c-v(.11,0,0),c+v(.11,0,0),.015,.015,mat=3)
        for q in(-1,1):s.add(3,2,0,(0,0),c+v(q*.095,0,0),(0,0,0),(.032,.058,0))
    else:
        hip=v(-.0,.945,0);J=person(s,hip,v(.02,1,0),v(1,0,0),{'R':((0,.085,.07),(1,0,0),(1,0,0)),'L':((-.12,.13,-.09),(1,0,0),(.9,-.4,0))},{'L':((.06,.87,-.22),(-1,0,-.3),(0,-1,0)),'R':((.04,.87,.24),(-1,0,.3),(0,-1,0))})
    return s,J
def ballc(e=True):
    s=S();r=.275
    if e:hip=v(0,.44,0);up=v(-.74,-.67,0);an=(.55,.63);bc=.68;ft=(1,-.12,0)
    else:hip=v(.07,.30,0);up=v(-.90,-.43,0);an=(.90,.585);bc=.95;ft=(-.25,1,0)
    fw=v(up[1],-up[0],0)
    J=person(s,hip,up,fw,{k:((an[0],an[1],z),(0,1,0),ft) for k,z in(('L',-.09),('R',.09))},{'L':((.02,.04,-.42),(0,0,-1),(1,0,-.4)),'R':((.02,.04,.42),(0,0,1),(1,0,.4))},{('ham',''):1,('glute',''):1,('calf',''):2,('erec',''):2} if e else {},look=v(-1,.05,0))
    s.cone(v(bc,r,0),v(bc,r,.001),r,r,mat=4);return s,J
def abd(e=True):
    s=S();hip=v(0,.95,0);t=math.radians(33 if e else 5);z=.10
    an=(.09+.855*math.sin(t),.95-.855*math.cos(t),z)
    J=person(s,hip,v(-.03 if e else 0,1,0),v(0,0,1),{'R':((-.09,.085,0),(0,0,1),(0,0,1)),'L':(an,(0,0,1),(.25*math.sin(t),-.1,1))},{'R':((-.55,1.18,.12),(-.3,-1,-.2),(-.7,.3,.3)),'L':((.17,1.08,.09),(1,0,-.35),(-.7,-.2,.45))},{('gmed','L'):1,('glute','L'):2,('gmed','R'):2,('obl',''):2} if e else {})
    x=-.68
    s.box(v(x,1.0,.12),v(.035,1.0,.035));s.box(v(x,.02,.12),v(.16,.025,.22));s.cone(v(x+.05,.13,.14),v(x+.05,.13,.10),.045,.045,mat=2)
    a=J['aL']+(J['kL']-J['aL'])*.13;d=nz(J['kL']-J['aL']);s.cone(a-d*.03,a+d*.03,.045,.046,mat=3);s.cone(v(x+.07,.13,.12),a,.006,.006,mat=3)
    return s,J
def cop(e=True):
    s=S();hip=v(0,.47,0) if e else v(.02,.30,0);up=v(-1,.02,0) if e else v(-.94,.33,0)
    J=person(s,hip,up,v(0,0,1),{'L':((.50,.565,-.39),(1,0,.6),(.15,0,-1)),'R':((.83,.13,.10),(0,0,1),(.35,-.25,1))},{'R':((-.47,.045,.27),(0,-1,-.4),(0,0,1)),'L':((-.08,.67,.10),(0,1,-.2),(.6,-.5,.3))},{('add','L'):1,('obl','R'):1,('obl','L'):2,('gmed','R'):2},look=v(-1,.05,0))
    s.box(v(.47,.462,-.33),v(.15,.04,.50),.03)
    for z in(-.72,-.12):s.box(v(.47,.21,z),v(.025,.21,.025),mat=3);s.box(v(.47,.02,z),v(.15,.02,.025),mat=3)
    return s,J
CAM=dict(db_sl_rdl=(-.17,.80,0,.98,-28,8),ball_leg_curl=(.14,.36,0,.95,14,3),cable_hip_abduction=(-.10,.98,0,1.10,-152,5),copenhagen_short=(.03,.40,0,.98,8,10))
POSE=dict(db_sl_rdl=rdl,ball_leg_curl=ballc,cable_hip_abduction=abd,copenhagen_short=cop)
def hip_for(sh,up,fwd,bend):
    """hip position that puts the middle of the shoulders at sh"""
    up=nz(v(*up));fwd=nz(v(*fwd)-up*v(*fwd).dot(up));k=math.radians(bend)/.5
    return v(*sh)-(up*(math.sin(k*.465)/k)+fwd*((1-math.cos(k*.465))/k) if k else up*.465)
if __name__=='__main__':
    import pickle;JJ={}
    for n,f in POSE.items():
        s,J=f();render(s,n,CAM[n]);JJ[n]=J
        if n!='copenhagen_short':s,J=f(False);render(s,n+'_0',CAM[n]);JJ[n+'_0']=J
    pickle.dump(JJ,open('out/J.pkl','wb'))

