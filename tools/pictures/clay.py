import numpy as np,sys
from PIL import Image
def sm(a,b,x):t=np.clip((x-a)/(b-a),0,1);return t*t*(3-2*t)
def clay(n):
    b=np.fromfile(f'out/{n}.buf','<f4').reshape(1040,1040,12);m=b[...,0];N=b[...,1:4];ao=b[...,5];sh=b[...,6]
    L=np.array([-.5,.95,.7]);L/=np.linalg.norm(L);nl=np.clip(N@L,0,1)
    base=np.ones((1040,1040,3))*[.86,.84,.82];base[m==2]=[.32,.35,.40];base[m==3]=[.20,.22,.25];base[m==4]=[.42,.60,.70]
    w1=b[...,7:8];w2=b[...,8:9]*(1-w1);base=base*(1-w2)+w2*np.array([.95,.62,.38]);base=base*(1-w1)+w1*np.array([.84,.16,.13])
    li=(.42+.22*N[...,1])*ao**1.0+.72*nl*(.25+.75*sh)*(.5+.5*ao);H=L+[0,0,1];H/=np.linalg.norm(H);sp=np.clip(N@H,0,1)**32*.16*sh
    c=base*li[...,None]+sp[...,None]+.10*(1-np.clip(N[...,2],0,1))[...,None]**3
    a=np.where((m>0)&(m<9),1.,0.);f=m==9;a=np.where(f,np.clip((1-ao)*.5+(1-sh)*.20,0,.65),a);c[f]=[.08,.09,.12]
    return np.dstack([np.clip(c,0,1)**.92,a])
if __name__=='__main__':
    im=Image.new('RGB',(2080,2080),'#F4F2EE')
    for i,n in enumerate(('db_sl_rdl','cable_hip_abduction','ball_leg_curl','copenhagen_short')):
        q=Image.fromarray((clay(n)*255).astype('u1'));im.paste(q,(i%2*1040,i//2*1040),q)
    im.resize((1200,1200),Image.LANCZOS).save('clay.png')
