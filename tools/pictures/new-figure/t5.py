"""Test poses 2: cat_cow, pull_up, goblet_squat."""
from t1 import *
from scipy.optimize import least_squares
Jp=lambda a:pose(B,fine=False,**a)[1]
@lru_cache(None)
def catp(e):
    bend=-25 if e else 64           # solid = sag (cow), outline = round (cat): then both back lines show
    wx=.52
    def mk(x):
        c,hx=x;up=v(math.cos(c),math.sin(c),0)
        return dict(hip=(hx,.037+TH*.997,0),up=up,fwd=(up[1],-up[0],0),legs={k:((-SH_,.052,q*.10),(1,-.5,0),(-1,-.20,0)) for k,q in(('L',-1),('R',1))},arms={k:((wx,WY,q*.185),(-1,0,q*.35),(1,0,q*.05),(0,-1,0),-.17) for k,q in(('L',-1),('R',1))},look=v(-.05,1,0) if e else v(.52,-.86,0),bend=bend)
    f=lambda x:(lambda J:[(ang(J['sR'],J['eR'],J['wR'])-(168 if e else 163))/8+20*np.linalg.norm(J['wR']-v(wx,WY,.185)),(J['sR'][0]-wx-.0)*12,x[1]*4])(Jp(mk(x)))
    x=least_squares(f,[.05 if e else .62,0],diff_step=.02).x;print('cat' if not e else 'cow','start angle',round(math.degrees(x[0])),'hip x',x[1].round(3));return mk(x)
def cat(s,e):return catp(e),({('erec',''):1} if e else {})
WY=.034
BY=2.34
@lru_cache(None)
def pupp(e):
    zb=.17 if e else .02;pn=(0,0,-1)
    def mk(hy):return dict(hip=(0,hy,zb),up=(0,1,-.02 if not e else .10),fwd=(0,0,-1),legs={k:((q*.07,hy-.90,zb+.17),(q*.05,0,-1),(0,-.80,-.60)) for k,q in(('L',-1),('R',1))},arms={k:(grip((q*.34,BY,0),(0,1,0),pn),(q*.6,-1,-.25 if e else .15),(0,1,0),pn,1) for k,q in(('L',-1),('R',1))},look=(0,1,.10 if e else 0))
    if e:return mk(1.752)
    f=lambda x:(lambda J:[(ang(J['sR'],J['eR'],J['wR'])-171)/8+20*np.linalg.norm(J['gR']-v(.34,BY,0))])(Jp(mk(x[0])));return mk(least_squares(f,[1.10],diff_step=.01).x[0])
def pup(s,e):
    s.cone(v(-.70,BY,0),v(.70,BY,0),.0145,.0145,mat=3)
    for q in(-1,1):s.box(v(q*.72,1.19,0),v(.03,1.19,.03));s.box(v(q*.72,.02,0),v(.04,.02,.25))
    return pupp(e),({('lat',''):1} if e else {})
def gob(s,e):
    h=v(0,.505,-.285) if e else v(0,.995,-.02);t=math.radians(25 if e else 0);up=v(0,math.cos(t),math.sin(t));fw=v(0,-up[2],up[1]);c=h+up*GC[0]+fw*GC[1]
    ax=nz(up-fw*.080);c=c-fw*.008;top=c+ax*.10;s.cone(c-ax*.12,top,.014,.014,mat=3);cyl(s,top,ax,.032,.062);cyl(s,c-ax*.10,ax,.032,.062)
    return dict(hip=h,up=up,fwd=fw,legs={k:((q*.19,.076,0),(q*.33,0,1),(q*.466,0,1)) for k,q in(('L',1),('R',-1))},arms={k:(tuple(c+ax*GC[2]+v(q*GC[3],0,0)+fw*GC[4]),(q*.45,-1,.05),tuple(ax+v(q*.36,0,0)),(-q,.36,0),.50) for k,q in(('L',1),('R',-1))},look=(0,.97,.2 if e else 0)),({('quad',''):1,('glute',''):2} if e else {})
GC=[.375,.199,.020,.046,.0]
def near(X,p,r=.05):return X[np.linalg.norm(X-np.asarray(p),axis=1)<r]
if __name__=='__main__':
    w=sys.argv[1:] or['c','u','g'];ns=[]
    if 'c' in w:
        ns.append('cat_cow');r=draw('cat_cow',cat,(.10,.47,0,.80,-10,7),lambda c,n:Aw(c,(.20,.86,0),(.20,1.08,0),0,True))
        for e in(1,0):
            X,J=r[e];m=abs(X[:,2])<.03;bk=[X[m&(abs(X[:,0]-x)<.02),1].max().round(3) for x in(0,.1,.2,.3,.4)];bl=[X[m&(abs(X[:,0]-x)<.02),1].min().round(3) for x in(.1,.2,.3)];lg=X[X[:,0]<-.05]
            print('cow' if e else 'cat','back line',bk,'belly',bl,'thigh from vertical',round(math.degrees(math.atan2(J['hR'][0]-J['kR'][0],J['hR'][1]-J['kR'][1]))),'lowest',X[:,1].min().round(3),'foot low',X[X[:,0]<-.42,1].min().round(3),'knee low',X[abs(X[:,0]-J['kR'][0])<.05,1].min().round(3),'hand low',X[X[:,0]>.5,1].min().round(3),'palm low',X[(X[:,0]>.52)&(X[:,0]<.60),1].min().round(3),'shoulder over wrist cm',round((J['sR'][0]-J['wR'][0])*100,1))
    if 'u' in w:
        ns.append('pull_up');r=draw('pull_up',pup,(0,1.32,0,1.38,18,3),lambda c,n:Aw(c,(.50,1.50,0),(.50,1.95,0)))
        for e in(1,0):
            X,J=r[e];hd=X[(X[:,1]>J['head'][1]-.14)&(abs(X[:,0])<.05)];ch=hd[hd[:,2]<J['head'][2]-.07];print('top' if e else 'hang','hip',J['hip'].round(3),'chin above bar cm',round((ch[:,1].min()-BY)*100,1) if len(ch) else '','bar to body cm',round((np.hypot(X[abs(X[:,0])<.12][:,1]-BY,X[abs(X[:,0])<.12][:,2]).min()-.0145)*100,1),'grip err',(J['gR']-v(.34,BY,0)).round(3))
    if 'g' in w:
        ns.append('goblet_squat');r=draw('goblet_squat',gob,(0,.84,-.06,1.0,58,8),lambda c,n:Aw(c,(0,1.15,-.78),(0,.70,-.78),0,True))
        X,J=r[1];print('thigh above level',round(math.degrees(math.asin((J['hR'][1]-J['kR'][1])/TH))),'shin forward',round(math.degrees(math.atan2(np.linalg.norm((J['kR']-J['aR'])[[0,2]]),(J['kR']-J['aR'])[1]))),'foot low',X[:,1].min().round(3))
        h=v(0,.505,-.285);t=math.radians(25);up=v(0,math.cos(t),math.sin(t));fw=v(0,-up[2],up[1]);W2=W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('spine','breast','pelvis','root'))]].sum(1)>.7
        for d in(.10,-.10):
            c=h+up*(GC[0]+d)+fw*GC[1];P_=X[W2];r_=P_-c;ax_=r_@up;rad=np.linalg.norm(r_-ax_[:,None]*up,axis=1);print('bell to chest gap cm',round((rad[abs(ax_)<.035].min()-.062)*100,1))
    ims=[]
    for n in ns:im=rgba(n);im.save(f'out/N_{n}.png');ims.append(im)
    W=Image.new('RGB',(1000*len(ims),1000),'#1A1D22')
    for i,im in enumerate(ims):t=im.resize((1000,1000),Image.LANCZOS);W.paste(t,(i*1000,0),t)
    W.save('l2.png')
