"""First ten with the new figure: the five test poses plus five new body positions."""
import t5
from t5 import *
AL=sum(LA)
def res(mk,f,x0,step=.02):
    return least_squares(lambda x:f(Jp(mk(*x)),*x),x0,diff_step=step).x
@lru_cache(None)
def sidep():
    f=nz(v(.35,0,.94))
    def mk(th,hy):
        up=v(-math.cos(th),math.sin(th),0);lf=np.cross(up,v(0,0,1));hip=v(0,hy,0);hR=hip-lf*.11;aR=hR-up*(TH+SH_)*.9985;sx=-.478*math.cos(th)-.0
        wr=v(sx-.02,.036,0)+f*LA[1]*.995
        return dict(hip=hip,up=up,fwd=(0,0,1),legs={'R':(aR,(0,0,1),(.12,-.05,1)),'L':(aR+lf*.088+v(0,0,-.0),(0,0,1),(.12,.0,1))},arms={'R':(wr,(0,-1,0),f,(0,-1,0),-.10),'L':(hip+up*.150+lf*.176+v(0,0,.020),(-.1,1,-.25),nz(up*-.92+v(0,0,.36)-lf*.06),-lf,.06)},look=up)
    x=res(mk,lambda J,th,hy:[(J['aR'][1]-.078)*20,(J['eR'][1]-.040)*20,(J['eR'][0]-J['sR'][0])*4],[.24,.385]);print('side plank tilt',round(math.degrees(x[0]),1),'hip',x[1].round(3));return mk(*x)
def spl(s,e):return sidep(),{('obl','R'):1}
BT=.445
@lru_cache(None)
def benchp(e):
    hy=.530
    def mk(cy):
        arms={}
        for k,q in(('L',-1),('R',1)):
            c=v(-.475,cy,q*.205) if e else v(-.30,.765,q*.352);arms[k]=(grip(c,(0,1,0),(1,0,0)),(.45,-1,q*.75) if e else (.75,-1,q*.8),(0,1,0),(1,0,0),1)
        return dict(hip=(0,hy,0),up=(-1,0,0),fwd=(0,1,0),legs={k:((.43,.076,q*.235),(1,1,q*.1),(1,0,q*.25)) for k,q in(('L',-1),('R',1))},arms=arms)
    if not e:      # elbows 11 cm below the shoulder joint, 57 degrees from the body, forearms vertical
        import nd;a=mk(0)
        for k,q in(('L',-1),('R',1)):nd.put(a,k,v(.545,-.40,q*.737),v(0,1,0))
        return a,nd.Jp(a)['gR'][1]
    x=res(mk,lambda J,cy:[(ang(J['sR'],J['eR'],J['wR'])-170)/8+30*np.linalg.norm(J['gR']-v(-.475,cy,.205))],[1.14],.01)[0];return mk(x),x
def dbbench(s,e):
    a,cy=benchp(e);import nd;J=nd.Jp(a)
    for k in'LR':dumb(s,J['g'+k],(0,0,1),.045,.05)
    benchx(s,-.88,.20,BT);return a,({('pec',''):1} if e else {})
@lru_cache(None)
def rdlp(e):
    if e:
        t=math.radians(38);up=v(math.cos(t),math.sin(t),0);fw=v(up[1],-up[0],0)
        def mk(hy,cy,cx):
            hip=v(-.155,hy,0);c=v(cx,cy,-.20);return dict(hip=hip,up=up,fwd=fw,legs={'R':((0,.076,.09),(1,0,0),(1,0,.05)),'L':(tuple(hip-up*(TH+SH_)*.999+v(0,.0,-.11)),tuple(fw),tuple(-up*.35-v(-.1,1,0)))},arms={'L':(grip(c,D,(0,0,1)),(-1,0,-.3),D,(0,0,1),1),'R':(tuple(hip+up*.150-fw*.055+v(0,0,.200)),tuple(-fw*1.+v(0,0,.8)),tuple(nz(fw*.75-up*.55-v(0,0,.30))),(0,-.1,-1),.12)},look=v(.68,.73,0)),c
        g=lambda J,hy,cy,cx:[(ang(J['hR'],J['kR'],J['aR'])-157)/5,(ang(J['sL'],J['eL'],J['wL'])-171)/8+30*np.linalg.norm(J['gL']-v(cx,cy,-.20)),(J['sL'][0]-cx+.0)*8]
        x=res(lambda *x:mk(*x)[0],g,[.97,.60,.25],.01);return mk(*x)
    def mk(cy):c=v(.05,cy,-.255);return dict(hip=(0,1.0,0),up=(.02,1,0),fwd=(1,0,0),legs={'R':((0,.076,.09),(1,0,0),(1,0,.05)),'L':((-.05,.080,-.09),(1,0,0),(1,0,-.05))},arms={'L':(grip(c,D,(0,0,1)),(-1,0,-.3),D,(0,0,1),1),'R':((-.055,1.150,.200),(-1,0,.8),(.75,-.55,-.30),(0,-.1,-1),.12)}),c
    x=res(lambda *x:mk(*x)[0],lambda J,cy:[(ang(J['sL'],J['eL'],J['wL'])-171)/8+30*np.linalg.norm(J['gL']-v(.05,cy,-.255))],[.83],.01);return mk(*x)
def rdl(s,e):
    a,c=rdlp(e);dumb(s,c,(1,0,0));return a,({('ham','R'):1,('glute','R'):1,('gmed','R'):2,('erec',''):2} if e else {})
@lru_cache(None)
def lowp():
    t=math.radians(37);up=v(math.cos(t),math.sin(t),0);fw=v(up[1],-up[0],0)
    def mk(hy):
        h=v(-.15,hy,0);b=h+up*.155-fw*LB[0];return dict(hip=h,up=up,fwd=fw,legs={'R':((.10,.076,.095),(1,0,0),(1,0,.04)),'L':((-.50,.178,-.095),(1,-.1,0),(.80,-.60,0))},arms={'R':(tuple(b+v(0,0,.095)),(-.6,1,.9),tuple(nz(v(0,0,-1)-up*.15)),tuple(-fw),.42),'L':(tuple(b-fw*.052+v(0,0,-.085)+up*.012),(-.6,1,-.9),tuple(nz(v(0,0,1)-up*.15)),tuple(fw),.50)},look=v(.42,.90,0))
    x=res(mk,lambda J,hy:[(ang(J['hR'],J['kR'],J['aR'])-106)/5],[.77],.01);return mk(*x)
LB=[.062]
def low(s,e):return lowp(),{('quad','R'):1,('glute','R'):2}
@lru_cache(None)
def rowp(e):
    t=math.radians(12);up=v(math.cos(t),math.sin(t),0);fw=v(up[1],-up[0],0);h=v(-.10,BT+.040+TH*.995,0);sx=h[0]+.478*math.cos(t)
    def mk(cy,wx):
        c=v(-.075,.818,.250) if e else v(sx+.02,cy,.215)
        return dict(hip=h,up=up,fwd=fw,legs={'L':((h[0]-SH_+.0,BT+.055,-.10),(1,-.6,0),(-1,-.20,0)),'R':((-.09,.076,.215),(1,0,.1),(1,0,.12))},arms={'L':((wx,BT+.034,-.165),(-1,0,-.4),(1,0,0),(0,-1,0),-.17),'R':(grip(c,D,(0,0,-1)),(-1,.9,.15),D,(0,0,-1),1)},look=v(.95,.31,0)),c
    f=lambda J,cy,wx:[(ang(J['sL'],J['eL'],J['wL'])-168)/8+20*np.linalg.norm(J['wL']-v(wx,BT+.034,-.165)),0 if e else (ang(J['sR'],J['eR'],J['wR'])-171)/8+30*np.linalg.norm(J['gR']-v(sx+.02,cy,.215)),(wx-J['sL'][0])*1]
    x=res(lambda *x:mk(*x)[0],f,[.42,sx+.06],.01);a,c=mk(*x)
    if e:      # same elbow, forearm hangs (8 degrees), hand under the elbow
        import nd;J=nd.Jp(a);u=J['eR']-J['sR'];nd.put(a,'R',u,v(-.14,-1,0));c=nd.Jp(a)['gR']
    return a,c
def orow(s,e):
    a,c=rowp(e);dumb(s,c,(1,0,0),.05,.05);s.box(v(.02,BT-.04,-.13),v(.70,.04,.14),.025)
    for x in(-.52,.56):s.box(v(x,.19,-.13),v(.03,.19,.03),mat=3);s.box(v(x,.02,-.13),v(.03,.02,.2),mat=3)
    return a,({('lat','R'):1,('bi','R'):2} if e else {})
Dw=lambda a,b,bow=0,d=False:(lambda c,n:Aw(c,a,b,bow,d))
TEN=dict(deadlift=(dl,(.04,.86,0,1.06,-34,11),Dw((.86,.95,0),(.86,.50,0),0,True),0),db_shoulder_press=(shp,(0,.92,0,1.0,30,8),Dw((.56,1.22,0),(.56,1.58,0)),0),
 cat_cow=(t5.cat,(.13,.48,0,.82,-10,7),Dw((.20,.90,0),(.20,1.12,0),0,True),0),pull_up=(pup,(0,1.32,0,1.38,18,3),Dw((.52,1.45,0),(.52,1.90,0)),0),goblet_squat=(gob,(0,.84,-.06,1.0,58,8),Dw((0,1.15,-.78),(0,.70,-.78),0,True),0),
 side_plank=(spl,(.17,.38,0,.96,-24,6),lambda c,n:'',1),db_bench=(dbbench,(-.17,.63,0,.93,-62,28),Dw((-.475,.86,-.72),(-.475,1.20,-.72)),0),db_sl_rdl=(rdl,(-.10,.93,0,1.08,-28,8),lambda c,n:Aw(c,(-.30,1.20,0),(-.62,1.14,0))+Aw(c,(.62,.95,0),(.62,.55,0)),0),
 low_walk=(low,(-.05,.68,0,.86,-12,5),Dw((-.74,.80,0),(-.38,.80,0)),1),one_arm_row=(orow,(-.02,.70,0,.90,-16,18),Dw((.62,.42,.2),(.42,.78,.2),-10),0))
def sheet2(ns,fn,c=3,z=800):
    W=Image.new('RGB',(c*z,z*((len(ns)+c-1)//c)),'#1A1D22')
    for i,n in enumerate(ns):t=Image.open(f'out/N_{n}.png').resize((z,z),Image.LANCZOS);W.paste(t,(i%c*z,i//c*z),t)
    W.save(fn)
def J_up(J):return nz((J['sL']+J['sR'])/2-J['hip'])[1]
RS={}
if __name__=='__main__':
    ns=sys.argv[1:] or list(TEN)
    for n in ns:
        f,cam,ar,hold=TEN[n];RS[n]=draw(n,f,cam,ar,bool(hold));rgba(n).save(f'out/N_{n}.png');X,J=RS[n][1]
        if n=='side_plank':print(' lowest',X[:,1].min().round(3),'elbow under shoulder cm',round((J['eR'][0]-J['sR'][0])*100,1),'shoulder-hip-ankle',round(ang(J['sR'],J['hR'],J['aR'])),'forearm low',X[(X[:,0]<-.35),1].min().round(3),'foot low',X[X[:,0]>.75,1].min().round(3))
        if n=='db_bench':
            tr=W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('spine','pelvis','root','breast'))]].sum(1)>.7;print(' bench top',BT,'back low',X[tr,1].min().round(3),'foot low',X[X[:,0]>.3,1].min().round(3),'grip',J['gR'].round(3),'shoulder',J['sR'].round(3))
        if n=='db_sl_rdl':print(' torso',round(math.degrees(math.asin(J_up(J)))),'foot low',X[:,1].min().round(3),'grip-shoulder x cm',round((J['gL'][0]-J['sL'][0])*100,1))
        if n=='low_walk':
            tr=W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('spine','pelvis','root'))]].sum(1)>.8;hd=W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('finger','metac')) and b.endswith('.R')]].sum(1)>.8
            from scipy.spatial import cKDTree;print(' step cm',round((J['aR'][0]-J['aL'][0])*100),'right hand to back, nearest cm',round(cKDTree(X[tr]).query(X[hd])[0].min()*100,1),'low front',X[X[:,0]>0,1].min().round(3),'low back foot',X[X[:,0]<-.3,1].min().round(3))
        if n=='one_arm_row':
            m=(abs(X[:,0]-J['eR'][0])<.03)&(abs(X[:,2])<.05);print(' elbow above back line cm',round((J['eR'][1]-X[m,1].max())*100,1),'dumbbell x to hip cm',round((J['gR'][0]-J['hip'][0])*100,1),'knee low',X[(X[:,2]<0)&(X[:,0]<-.05)&(X[:,0]>-.2),1].min().round(3),'hand low',X[(X[:,2]<-.1)&(X[:,0]>.35)&(X[:,1]<.6),1].min().round(3),'bench',BT,'foot low',X[:,1].min().round(3))
        if n=='cat_cow':hd=J['head'];print(' neck/head',hd.round(3))
        if n=='pull_up':
            H_=X[(X[:,1]>J['head'][1]-.14)&(abs(X[:,0])<.05)];ch=H_[H_[:,2]<J['head'][2]-.07];print(' chin over bar cm',round((ch[:,1].min()-BY)*100-1.45,1),'bar to body cm',round((np.hypot(X[abs(X[:,0])<.12][:,1]-BY,X[abs(X[:,0])<.12][:,2]).min()-.0145)*100,1))
    sheet2(ns,'l2.png',min(3,len(ns)))
    sheet2(ns,'l4.png',min(3,len(ns)),1040)
