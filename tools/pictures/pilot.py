import sys,json
from body import *
from styles import blur,bgim,im8,svg,fig,edges,sm
from PIL import Image,ImageDraw,ImageFont
def cyl(s,c,X,h,r,mat=2):
    X=nz(v(*X));Y=nz(np.cross(X,v(.3,1,.2)));s.add(3,mat,0,(0,0),c,(0,0,0),(h,r,0),X,Y)
def dumb(s,c,ax,h=.05,r=.05):
    c=v(*c);ax=nz(v(*ax));s.cone(c-ax*(h+.04),c+ax*(h+.04),.0135,.0135,mat=3)
    for q in(-1,1):cyl(s,c+ax*q*(h+.032),ax,.03,r)
def rdl2(e):
    s=S()
    if e:
        hip=v(-.17,.875,0);up=nz(v(.82,.57,0));fw=nz(v(.57,-.82,0));sh=hip+up*.465;c=(sh[0]+.03,.53,-.18)
        J=person(s,hip,up,fw,{'R':((0,.085,.07),(1,0,0),(1,0,0)),'L':(tuple(hip-up*.852+v(0,.03,-.09)),(.57,-.82,0),(.5,-.85,0))},{'L':(GR(c,(0,-1,0),(0,0,1)),(-1,0,-.3),(0,-1,0),(0,0,1),1),'R':(tuple(hip+up*.19-fw*.12+v(0,0,.05)),(-.3,.3,1),(-.9,-.4,-.5),(0,-1,0),.1)},{('ham','R'):1,('glute','R'):1,('gmed','R'):2,('erec',''):2},look=v(.75,.66,0))
    else:
        c=(.06,.80,-.24);J=person(s,v(0,.945,0),v(.02,1,0),v(1,0,0),{'R':((0,.085,.07),(1,0,0),(1,0,0)),'L':((-.05,.09,-.09),(1,0,0),(1,0,0))},{'L':(GR(c,(0,-1,0),(0,0,1)),(-1,0,-.3),(0,-1,0),(0,0,1),1),'R':((.04,.87,.24),(-1,0,.3),(0,-1,0),(0,0,-1),.2)})
    dumb(s,c,(1,0,0));return s,J
def abd2(e):
    s=S();t=math.radians(33 if e else 4);z=.10;an=(.09+.855*math.sin(t),.95-.855*math.cos(t),z)
    J=person(s,v(0,.95,0),v(-.03 if e else 0,1,0),v(0,0,1),{'R':((-.09,.085,0),(0,0,1),(0,0,1)),'L':(an,(0,0,1),(.2*math.sin(t),-.1,1))},{'R':((-.57,1.18,.10),(-.3,-1,-.2),(-1,.15,.1),(0,0,1),.75),'L':((.07,1.17,.135),(1,-.2,-.2),(-1,.1,.1),(0,-.1,-1),.15)},{('gmed','L'):1,('glute','L'):2,('gmed','R'):2} if e else {})
    x=-.70;s.box(v(x,1.0,.12),v(.035,1.0,.035));s.box(v(x,.02,.12),v(.16,.025,.22));cyl(s,(x+.06,.13,.12),(0,0,1),.02,.05)
    a=J['aL']+(J['kL']-J['aL'])*.13;d=nz(J['kL']-J['aL']);cyl(s,a,d,.03,.05,3);
    if e:s.cone(v(x+.09,.10,.12),a,.007,.007,mat=3)
    return s,J
def bench(e):
    s=S();c=v(-.36,.665,0) if e else v(-.45,1.115,0);arms={}
    for k,q in(('L',-1),('R',1)):
        p=c+v(0,0,q*.35);arms[k]=(GR(p,(-.1,1,0),(1,.1,0)),(.45,-1,q*.75),(-.1,1,0),(1,.1,0),1)
    J=person(s,v(0,.535,0),v(-1,0,0),v(0,1,0),{'L':((.40,.085,-.22),(1,1,0),(1,0,-.25)),'R':((.40,.085,.22),(1,1,0),(1,0,.25))},arms,{('pec',''):1,('tri',''):2} if e else {})
    s.cone(c-v(0,0,.88),c+v(0,0,.88),.014,.014,mat=3)
    for q in(-1,1):cyl(s,c+v(0,0,q*.70),(0,0,1),.022,.17)
    s.box(v(-.33,.405,0),v(.56,.04,.14),.025)
    for x in(-.75,.10):s.box(v(x,.19,0),v(.03,.19,.03),mat=3);s.box(v(x,.02,0),v(.03,.02,.2),mat=3)
    return s,J
def splank(e):
    s=S();up=nz(v(-.97,.24,0));hip=v(0,.391,0);lf=np.cross(up,v(0,0,1));sh=hip+up*.465-lf*.182;f=nz(v(.45,0,.9));wr=v(sh[0],sh[1]-.289,0)+f*.26
    J=person(s,hip,up,v(0,0,1),{'R':((.795,.052,0),(0,0,1),(.15,0,1)),'L':((.80,.128,0),(0,0,1),(.15,0,1))},{'R':(tuple(wr),(0,-1,0),tuple(f),(0,-1,0),.05),'L':((-.06,.61,.09),(-.2,1,-.2),(.7,-.5,.15),(0,-1,-.3),.15)},{('obl','R'):1,('gmed','R'):2},look=v(-1,.2,0));return s,J
def wcurl(e):
    s=S();t=math.radians(30 if e else -50);hd=v(math.cos(t),math.sin(t),0);pn=v(-math.sin(t),math.cos(t),0);wr=v(.665,.466,.07)
    J=person(s,v(-.06,.43,0),v(.74,.67,0),v(.67,-.74,0),{'R':((-.26,.075,.12),(1,-.5,0),(-.6,-.8,0)),'L':((-.26,.075,-.12),(1,-.5,0),(-.6,-.8,0))},{'R':(tuple(wr),(-.2,-1,.3),tuple(hd),tuple(pn),1),'L':((.44,.455,-.09),(-.2,-1,-.4),(1,-.08,0),(0,-1,0),.05)},{('flex','R'):1} if e else {},look=v(.45,.9,0))
    dumb(s,wr+hd*.088+pn*.028,(0,0,1),.05,.04);s.box(v(.39,.395,0),v(.245,.035,.15),.022)
    s.box(v(.52,.18,0),v(.025,.18,.025),mat=3);s.box(v(.52,.02,0),v(.025,.02,.18),mat=3);return s,J
P=dict(db_sl_rdl=(rdl2,(-.13,.88,0,1.0,-28,8)),cable_hip_abduction=(abd2,(-.02,.97,0,1.10,146,6)),bench_press=(bench,(-.13,.56,0,.98,-38,20)),side_plank=(splank,(.12,.34,0,.90,-30,13)),wrist_curl=(wcurl,(.46,.52,0,.46,32,14)))
HOLD={'side_plank'}
NR=[1040]
def rend(n,only=None):
    f,cam=P[n]
    for e in((1,) if n in HOLD else(1,0)):
        s,J=f(bool(e));allp=s.p
        for t,m in(('b',lambda q:q[1]<1.5),('q',lambda q:q[1]>1.5)):
            s.p=[q for q in allp if m(q)]
            if s.p:render(s,f'P_{n}_{e}{t}',cam,NR[0])
def rd(f):
    a=np.fromfile(f,'<f4');k=int(round((a.size/12)**.5));a=a.reshape(k,k,12);return a if k==1040 else a.repeat(1040//k,0).repeat(1040//k,1)
def load(n,e):
    import os
    r=[]
    for t in'bq':
        f=f'out/P_{n}_{e}{t}.buf'
        r.append(rd(f) if os.path.exists(f) else np.zeros((1040,1040,12),'f4'))
    return r
BL=np.array([.35,.80,1.]);ST=np.array([.80,.87,.95])
def draw(n,ar):
    b,q=load(n,1);o=np.asarray(bgim('#15386A','#060D1F').convert('RGB'))/255.
    B=(b[...,0]==1);Q=(q[...,0]>1)&(q[...,0]<9)
    fz=lambda b,B:np.where(B,b[...,4],9.)
    zb,zq=fz(b,B),fz(q,Q)
    # start position: outline of what moves, drawn behind
    if n not in HOLD:
        b0,q0=load(n,0);B0=b0[...,0]==1;Q0=(q0[...,0]>1)&(q0[...,0]<9)
        gl=np.zeros(B.shape);gf=np.zeros(B.shape)
        for x0,M0,x1,M1 in((b0,B0,b,B),(q0,Q0,q,Q)):
            mv=M0&(~M1|(np.abs(x0[...,4]-x1[...,4])>.012));mv=blur(mv.astype(float),5)>.5
            y=x0.copy();y[...,0]=np.where(M0,1,0);ed=edges(y,.04,-1)
            gl=np.maximum(gl,ed*(blur(mv.astype(float),4)>.35));gf=np.maximum(gf,(mv&M0)*(.35+.65*(1-np.clip(x0[...,3],0,1))))
        o=o+gf[...,None]*np.array([.20,.30,.42])*.75
        gl=np.clip(blur(gl,1.6)*1.7,0,1)
        o=o*(1-.85*gl[...,None])+.85*gl[...,None]*np.array([.72,.86,1.])
    L=nz(v(-.5,.95,.7))
    def shp(o,x,M,c,al):
        nn=np.clip(x[...,3],0,1);rim=(1-nn)**1.8;lam=np.clip(x[...,1:4]@L,0,1)
        k=c*(al[0]+al[1]*rim+al[2]*lam)[...,None];return np.where(M[...,None],o*(1-al[3])+k,o)
    fl=(b[...,0]==9);sha=np.where(fl,(1-b[...,5])*.6+(1-b[...,6])*.25,0);o=o*(1-.55*np.clip(sha,0,1)[...,None])
    qb=Q&(zq>=zb);qf=Q&(zq<zb)
    o=shp(o,q,qb|(qf&~B),ST,(.10,.55,.30,.72))
    o=shp(o,b,B,BL,(.11,.95,.13,.90))
    w1=b[...,7]*B;w2=b[...,8]*(1-b[...,7])*B;sh=.62+.55*np.clip(b[...,3],0,1)
    o=o*(1-.92*w1[...,None])+w1[...,None]*np.array([1,.38,.14])*sh[...,None];o=o*(1-.8*w2[...,None])+.85*w2[...,None]*np.array([1,.76,.25])*sh[...,None]
    o=o+blur(w1,20)[...,None]*np.array([.6,.18,.05])+blur(w2,14)[...,None]*np.array([.18,.12,.02])
    o=shp(o,q,qf&B,ST,(.06,.55,.20,.40))
    if n not in HOLD:
        fr=blur((np.minimum(fz(b0,B0),fz(q0,Q0))<np.minimum(zb,zq)-.02).astype(float),3);g=(gl*fr*.8)[...,None];o=o*(1-g)+g*np.array([.78,.90,1.])
    e=im8(o).convert('RGBA');e.alpha_composite(svg(ar(P[n][1],n)));return e.convert('RGB')
def A(cam,a,b,bow=0,w=8,dbl=False):return fig.arrow('',proj(a,cam),proj(b,cam),bow,'#FFFFFF','#0A1730',w,dbl)
AR=dict(db_sl_rdl=lambda c,n:A(c,(-.27,1.10,0),(-.66,1.10,0),0)+A(c,(.52,.84,0),(.52,.48,0),0,8,True),
 cable_hip_abduction=lambda c,n:A(c,(.24,-.04,.1),(.74,.10,.1),-16),
 bench_press=lambda c,n:A(c,(-.95,1.12,0),(-.95,.76,0),0,8,True),
 side_plank=lambda c,n:A(c,(.10,.02,.15),(.10,.19,.15),0),
 wrist_curl=lambda c,n:A(c,(.90,.38,.07),(.87,.58,.07),18))
if __name__=='__main__':
    ns=[a for a in sys.argv[1:]] or list(P)
    for n in ns:rend(n)
    for n in ns:draw(n,AR[n]).save(f'out/G_{n}.png')
    im=Image.new('RGB',(1560,1040))
    for i,n in enumerate(ns):im.paste(Image.open(f'out/G_{n}.png').resize((518,518),Image.LANCZOS),(i%3*520,i//3*520))
    im.save('pilot_sheet.png')
