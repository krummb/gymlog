from skin import *
from PIL import Image
def shade(b,bg=(.10,.115,.135)):
    M=b[...,0]==1;nn=np.clip(b[...,3],0,1);L=nz([-.5,.95,.7]);t=.27+.62*(1-nn)**1.8+.24*np.clip(b[...,1:4]@L,0,1);o=np.ones(b.shape[:2]+(3,))*bg
    o[M]=np.clip(np.array([.35,.80,1.])*t[...,None],0,1)[M];sh=M&(b[...,9]>.5);o[sh]=(np.array([.42,.47,.55])*t[...,None])[sh];return Image.fromarray((o*255).astype('u1'))
def sheet(Bs,fn,yaws=(0,40,90,180),cy=.93,H=.98):
    W=Image.new('RGB',(520*len(yaws),700*len(Bs)))
    for r,B in enumerate(Bs):
        X=B.S2@(B.S1@B.X);N=normals(X,B.Q);z=np.zeros(len(X))
        for i,y in enumerate(yaws):W.paste(shade(ras(X,N,B.Q,z,z,z,'out/look',(0,cy,0,H,y,3),700)).crop((90,0,610,700)),(i*520,r*700))
    W.save(fn)
def mscheck(B,groups,fn):
    X=B.S2@(B.S1@B.X);N=normals(X,B.Q);M=masks(B);W=Image.new('RGB',(520*4,700*len(groups)))
    for r,g in enumerate(groups):
        w=np.max([M[m+s] for m in g for s in 'LR'],0)
        for i,y in enumerate((0,50,120,180)):
            b=ras(X,N,B.Q,w,w*0,0*X[:,0],'out/look',(0,.93,0,.98,y,3),700);im=np.asarray(shade(b)).copy();im[(b[...,0]==1)&(b[...,7]>.5)]=[245,105,40];W.paste(Image.fromarray(im).crop((90,0,610,700)),(i*520,r*700))
    W.save(fn)
EX={'torso/torso-vshape-incr':.25,'pelvis/bulge-decr':1.,'torso/torso-muscle-pectoral-decr':.25,'hip/hip-scale-horiz-decr':.25}
BODY=lambda f=.5:Body(shape(.78,.30,EX,f))
def posed(B,M,X,cam,hi={},n=1040,name='out/look'):
    N=normals(X,B.Q);w=[np.max([M[m+s] for (m,sd),k in hi.items() if k==lv for s in (sd or 'LR')]+[np.zeros(len(X))],0) for lv in(1,2)]
    return ras(X,N,B.Q,w[0],w[1],0*X[:,0],name,cam,n)
def show(b):
    im=np.asarray(shade(b)).copy();im[(b[...,0]==1)&(b[...,8]>.5)]=[245,195,60];im[(b[...,0]==1)&(b[...,7]>.5)]=[245,105,40];return Image.fromarray(im)
if __name__=='__main__':
    B=BODY();M=masks(B);W=Image.new('RGB',(2100,1400))
    print({k:B.J[k].round(3).tolist() for k in('l-upper-leg','l-knee','l-ankle','l-shoulder','l-elbow','l-hand','neck','head')})
    U=(0,1,0);Z_=(0,0,1);D_=(0,-1,0)
    st=dict(hip=(0,.945,0),up=U,fwd=Z_,legs={'L':((.11,.085,0),Z_,(.15,0,1)),'R':((-.11,.085,0),Z_,(-.15,0,1))},arms={'L':((.27,.87,.05),(.4,0,-1),(.05,-1,.1),(-1,0,0),.25),'R':((-.27,.87,.05),(-.4,0,-1),(-.05,-1,.1),(1,0,0),.25)})
    X,P=pose(B,**st)
    for i,y in enumerate((0,40,90)):W.paste(show(posed(B,M,X,(0,.93,0,.98,y,3),n=700)),(i*700,0))
    up=nz(v3(.88,.47,0));sh=v3(.12,.90,0);hip=sh-up*.47;b=v3(.085,.215,0)
    X,P=pose(B,hip,up,(.47,-.88,0),{'L':((0,.085,-.11),(1,0,0),(1,0,-.1)),'R':((0,.085,.11),(1,0,0),(1,0,.1))},{k:(tuple(b+[0,.088,0]+v3(.028,0,q*.25)),(-.6,0,q),D_,(-1,0,0),1) for k,q in(('L',-1),('R',1))},look=(.45,.89,0))
    W.paste(show(posed(B,M,X,(.02,.70,0,.9,-34,11),{('glute',''):1,('ham',''):1,('erec',''):2},700)),(0,700));W.paste(show(posed(B,M,X,(.02,.70,0,.9,0,3),{},700)),(700,700))
    X,P=pose(B,(0,.53,0),U,Z_,{'L':((.22,.085,.42),(.15,1,.3),(.2,0,1)),'R':((-.22,.085,.42),(-.15,1,.3),(-.2,0,1))},{k:((q*.20,1.54,.0),(q,-1,.15),U,Z_,1) for k,q in(('L',1),('R',-1))})
    W.paste(show(posed(B,M,X,(0,.88,0,.96,24,6),{('delt',''):1},700)),(1400,700));W.save('l1.png')
