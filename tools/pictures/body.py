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
    s.cone(g(-.055,.04,0),g(.055,.04,0),.084,.084,.025)
    s.cone(g(0,.1,0),g(0,.25,.003),.074,.072,.035)
    s.cone(g(-.05,.35,0),g(.05,.35,0),.080,.080,.035);s.cone(g(-.085,.44,-.005),g(.085,.44,-.005),.066,.066,.025)
    if headc is None:s.cone(g(0,.48,-.012),g(0,.64,.012),.037,.033,.012)
    hu=look if look is not None else uc;hu=nz(hu);hf=nz(fc-hu*fc.dot(hu)) if abs(hu.dot(fc))<.95 else fc
    hc=g(0,.60,.01)+hu*.115+hf*.02
    if headc is not None:hc=v(*headc);s.cone(g(0,.5,0),hc-hu*.07,.037,.033,.012)
    s.ell(hc,(.074,.108,.092),lf,hu,.02);s.ell(hc-hu*.052+hf*.04,(.05,.055,.05),lf,hu,.02);s.ell(hc-hu*.02+hf*.093,(.012,.022,.016),lf,hu,.008)
    J['head']=hc;J['hip']=hip;J['neck']=g(0,.5,0)
    for sd,q in(('L',1),('R',-1)):
        s.cone(g(q*.022,.525,-.022),g(q*.14,.487,-.015),.024,.030,.012,W('trap',sd))
        s.ell(g(q*.072,.405,.052),(.092,.080,.048),*ax(.405),.008,W('pec',sd))
        for y in(.13,.2,.27):s.ell(g(q*.03,y,.060),(.034,.035,.022),*ax(y),.005,W('abs',sd))
        if ('abs','') in hi:s.cone(g(q*.030,.10,.050),g(q*.034,.33,.056),.036,.036,.006,W('abs',sd))
        s.cone(g(q*.066,.13,.030),g(q*.076,.30,.030),.046,.046,.006,W('obl',sd))
        s.cone(g(q*.10,.38,-.03),g(q*.045,.17,-.04),.052,.034,.006,W('lat',sd))
        if B_ or T_:
            for i in range(8):s.cone(g(q*.030,.04+.05*i,-.056),g(q*.030,.09+.05*i,-.056),.036,.036,.006,W('erec',sd))
        else:s.cone(g(q*.028,.06,-.056),g(q*.028,.36,-.056),.028,.03,.006,W('erec',sd))
        if ('neckf','') in hi:s.cone(g(q*.034,.625,.030),g(q*.016,.515,.030),.019,.017,.006,W('neckf',sd))
        s.ell(g(q*.05,.40,-.052),(.044,.085,.030),*ax(.40),.006,W('rhom',sd))
        s.ell(g(q*.066,-.012,-.058),(.070,.084,.064),lf,up,.006,W('glute',sd))
        s.ell(g(q*.106,.082,-.018),(.054,.092,.070),lf,up,.006,W('gmed',sd))
        # leg
        an,pole,ft=legs[sd];h=g(q*.09,0,0);an=v(*an);kn,n=ik(h,an,.435,.425,v(*pole));J['h'+sd],J['k'+sd],J['a'+sd]=h,kn,an
        d=nz(kn-h);out=np.cross(n,d);out=out*(1 if out.dot(lf*q)>0 else -1) if abs(out.dot(lf*q))>.05 else np.cross(n,d)
        L=lambda t,f=0,o=0:h+(kn-h)*t+n*f+out*o
        s.cone(h,kn,.066,.045,.02)
        s.cone(L(.14,.03,.018),L(.82,.024,.014),.05,.036,.006,W('quad',sd));s.ell(L(.8,.028,-.028),(.03,.055,.03),nz(out),d,.008,W('quad',sd))
        s.cone(L(.12,-.028,.016),L(.9,-.026,.022),.05,.025,.006,W('ham',sd));s.cone(L(.12,-.03,-.02),L(.9,-.024,-.022),.046,.024,.006,W('ham',sd))
        s.cone(L(.04,.020,-.040),L(.70,.010,-.026),.050,.032,.006,W('add',sd))
        s.ell(kn+n*.022,(.034,.04,.03),nz(np.cross(d,n)),d,.012)
        d2=nz(an-kn);n2=nz(n-d2*n.dot(d2));o2=np.cross(n2,d2);M=lambda t,f=0,o=0:kn+(an-kn)*t+n2*f+o2*o
        s.cone(kn,an,.039,.029,.016)
        for o in(.02,-.02):s.cone(M(.12,-.022,o),M(.55,-.012,o*.6),.037,.022,.006,W('calf',sd))
        s.cone(M(.12,.014,.01),M(.7,.008,.006),.032,.022,.006,W('tib',sd))
        ft=nz(v(*ft));dn=nz(d2-ft*d2.dot(ft)) if abs(d2.dot(ft))<.97 else d2;sw=np.cross(ft,dn)
        s.cone(an+dn*.045-ft*.045,an+dn*.05+ft*.10,.034,.03,.02);s.cone(an+dn*.055+ft*.08-sw*.018,an+dn*.06+ft*.165-sw*.012,.026,.02,.015);s.cone(an+dn*.055+ft*.08+sw*.018,an+dn*.06+ft*.155+sw*.012,.026,.019,.015)
        if ('hipf',sd) in hi:m_=h+fwd*.066+lf*q*.004;s.cone(g(q*.088,.085,.052),m_,.036,.042,.006,W('hipf',sd));s.cone(m_,L(.40,.046,.008),.042,.034,.006,W('hipf',sd))
        # arm
        wr,pole,hd=arms[sd][:3];pn=arms[sd][3] if len(arms[sd])>3 else None;cu=arms[sd][4] if len(arms[sd])>4 else .12;sh=g(q*.182,.465,-.005);wr=v(*wr);el,n=ik(sh,wr,.29,.26,v(*pole));J['s'+sd],J['e'+sd],J['w'+sd]=sh,el,wr
        s.ell(sh+(el-sh)*.12+lc*q*.008,(.056,.075,.058),lf,nz(sh-el) if abs(nz(sh-el).dot(lf))<.9 else up,.006,W('delt',sd)) if 0 else s.cone(sh+lc*q*.004,sh+(el-sh)*.38,.06,.03,.006,W('delt',sd))
        if ('rdelt','') in hi:s.ell(sh+lc*q*.012-fc*.032+uc*.006,(.060,.050,.040),lc,uc,.008,W('rdelt',sd))
        if ('rdelt',sd) in hi:s.ell(sh+lc*q*.034-fc*.012+uc*.004,(.044,.062,.052),lc,uc,.008,W('rdelt',sd))
        s.cone(sh,el,.035,.031,.012);b=-n
        s.cone(sh+(el-sh)*.32+b*.016,sh+(el-sh)*.8+b*.01,.032,.024,.006,W('bi',sd));s.cone(sh+(el-sh)*.25-b*.016,sh+(el-sh)*.8-b*.01,.033,.022,.006,W('tri',sd))
        hd=nz(v(*hd));fa=nz(wr-el);pn=v(*pn) if pn is not None else (-lc*q)
        pn=nz(pn-hd*pn.dot(hd)) if abs(nz(pn).dot(hd))<.97 else nz(np.cross(hd,uc));pf=nz(pn-fa*pn.dot(fa))
        s.cone(el,wr,.031,.023,.015)
        s.cone(el+(wr-el)*.04+pf*.013,el+(wr-el)*.62+pf*.008,.034,.021,.007,W('flex',sd));s.cone(el+(wr-el)*.04-pf*.013,el+(wr-el)*.6-pf*.007,.032,.02,.007,W('ext',sd))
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

