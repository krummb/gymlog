from studio import *
D=(0,-1,0)
def stand(s,e):
    return dict(hip=(0,1.006,0),up=(0,1,0),fwd=(0,0,1),legs={'L':((.115,.076,-.01),(.1,0,1),(.16,0,1)),'R':((-.115,.076,-.01),(-.1,0,1),(-.16,0,1))},arms={k:((q*.268,.930,.035),(q*.35,0,-1),(-q*.02,-1,.10),(-q,0,-.35),.20) for k,q in(('L',1),('R',-1))}),{}
from functools import lru_cache
BX=.075
TH,SH_=[np.linalg.norm(B.J['l-'+a]-B.J['l-'+b]) for a,b in(('upper-leg','knee'),('knee','ankle'))]
def dlb(kn_,T):
    sk=math.radians(14);kn=v(0,.076,0)+SH_*v(math.sin(sk),math.cos(sk),0);a=math.radians(270-14-kn_);h=kn+TH*v(math.cos(a),math.sin(a),0);t=math.radians(T);return h,v(math.cos(t),math.sin(t),0),v(BX,.215,0)
@lru_cache(None)
def dls():
    from scipy.optimize import least_squares
    def f(x):
        J=pose(B,fine=False,**dlp(*dlb(*x),1))[1];return [(ang(J['sR'],J['eR'],J['wR'])-171)/10+30*np.linalg.norm(J['wR']-v(*grip(v(BX,.215,.25),D,(-1,0,0)))),((J['sR'][0]-BX)-.03)*6,(x[0]-95)/8,(x[1]-29)/20]
    x=least_squares(f,[96,30],diff_step=.01).x;print('deadlift: knee, trunk',x.round(1));return x
def dlp(h,up,b,e):
    return dict(hip=h,up=up,fwd=v(up[1],-up[0],0),legs={k:((0,.076,q*.115),(1,0,q*.16),(1,0,q*.16)) for k,q in(('L',-1),('R',1))},arms={k:(grip(b+v(0,0,q*.25),D,(-1,0,0)),(-.6,0,q),D,(-1,0,0),1) for k,q in(('L',-1),('R',1))},look=v(.62,.78,0) if e else None)
def dl(s,e):
    if e:h,up,b=dlb(*dls())
    else:h=v(-.025,1.004,0);up=v(.03,1,0);b=v(.122,.838,0)
    plates(s,b,.68,.19)
    return dlp(h,up,b,e),({('glute',''):1,('ham',''):1,('erec',''):2} if e else {})
def shp(s,e):
    arms={}
    for k,q in(('L',1),('R',-1)):
        c=v(q*.225,1.775,.015) if e else v(q*.40,1.225,.03);arms[k]=(grip(c,(0,1,0),(0,0,1)),(q*1,-1,.15) if not e else (q,-.2,-.5),(0,1,0),(0,0,1),1);dumb(s,c,(1,0,0),.045,.05)
    s.box(v(0,.405,.10),v(.17,.035,.20),.025);s.box(v(0,.85,-.113),v(.15,.28,.03),.025);s.box(v(0,.19,.05),v(.03,.18,.03),mat=3);s.box(v(0,.02,.05),v(.05,.02,.28),mat=3);s.box(v(0,.02,-.20),v(.22,.02,.03),mat=3)
    return dict(hip=(0,.522,0),up=(0,1,0),fwd=(0,0,1),legs={k:((q*.20,.076,.45),(q*.1,1,.3),(q*.2,0,1)) for k,q in(('L',1),('R',-1))},arms=arms),({('delt',''):1,('tri',''):2} if e else {})
if __name__=='__main__':
    w=sys.argv[1:] or ['s','d','p'];G={}
    if 's' in w:
        for i,y in enumerate((0,40,90,180)):draw(f'st{i}',stand,(0,.92,0,.97,y,4),lambda c,n:'',True)
    if 'd' in w:
        r=draw('deadlift',dl,(.04,.86,0,1.06,-34,11),lambda c,n:Aw(c,(.86,.95,0),(.86,.50,0),0,True))
        for e in(1,0):
            X,J=r[e];b=v(BX,.215,0) if e else v(.122,.838,0);W=B.S2@(B.S1@B.W);lg=W[:,[i for i,x in enumerate(B.bn) if x.startswith(('lowerleg','upperleg','foot'))]].sum(1)>.6
            d=np.hypot(X[lg,0]-b[0],X[lg,1]-b[1]).min()-.014;sh=(J['sL']+J['sR'])/2;t=nz(sh-J['hip']);print('bar to leg gap cm',round(d*100,1),'torso',round(math.degrees(math.asin(t[1]))),'shoulder ahead of bar cm',round((sh[0]-b[0])*100,1),'grip err cm',[round(np.linalg.norm((J['g'+k]-b)[:2])*100,1) for k in'LR'],'hip',J['hip'].round(2),'shin',round(math.degrees(math.atan2(J['kR'][0]-J['aR'][0],J['kR'][1]-J['aR'][1]))))
    if 'p' in w:
        r=draw('db_shoulder_press',shp,(0,.92,0,1.0,30,8),lambda c,n:Aw(c,(.56,1.22,0),(.56,1.58,0)))
        X=r[1][0];u=X[(abs(X[:,0])<.16)&(X[:,2]>-.12)&(X[:,2]<.25)&(X[:,1]>.3)];bk=X[(X[:,1]>.6)&(X[:,1]<1.1)&(abs(X[:,0])<.14)]
        print('seat top .440, lowest body',u[:,1].min().round(3),'backrest front -.083, back',bk[:,2].min().round(3))
        for e in(1,0):print('wrist',r[e][1]['wL'].round(3),'shoulder',r[e][1]['sL'].round(3),'grip',r[e][1]['gL'].round(3))
    ns=(['st0','st1','st2','st3'] if 's' in w else [])+(['deadlift'] if 'd' in w else [])+(['db_shoulder_press'] if 'p' in w else [])
    ims=[]
    for n in ns:im=rgba(n);im.save(f'out/N_{n}.png');ims.append(im)
    c=min(3,len(ims));W=Image.new('RGB',(c*700,700*((len(ims)+c-1)//c)),'#1A1D22')
    for i,im in enumerate(ims):t=im.resize((700,700),Image.LANCZOS);W.paste(t,(i%c*700,i//c*700),t)
    W.save('l1.png')
