"""Labelled muscle chart for checking placement and strand direction."""
from studio import *
from t1 import stand
import colorsys
NAME=dict(rf='Rectus femoris',vl='Vastus lateralis',vm='Vastus medialis',sart='Sartorius',add='Adductors',bf='Biceps femoris',semi='Semitendinosus / -membranosus',gl='Gastrocnemius, outer',gm='Gastrocnemius, inner',sol='Soleus',ta='Tibialis anterior',per='Peroneals',bi='Biceps',bra='Brachialis',tla='Triceps, outer head',tlo='Triceps, long head',brr='Brachioradialis',flex='Forearm flexors',ext='Forearm extensors',pec='Pectoralis major',pu='Pectoralis, upper',pl='Pectoralis, middle and lower',tu='Trapezius, upper',tm='Trapezius, middle',tl='Trapezius, lower',scm='Sternocleidomastoid',rho='Rhomboids (highlight only)',hf='Iliopsoas (highlight only)',rft='Rectus femoris, top (highlight only)',ab1='Rectus abdominis',ab2='Rectus abdominis',ab3='Rectus abdominis',ab4='Rectus abdominis',ser1='Serratus anterior',ser2='Serratus anterior',ser3='Serratus anterior',obl='External oblique',lat='Latissimus dorsi',sca='Infraspinatus / teres',trap='Trapezius',lum='Lower back (erector, visible part)',glu='Gluteus maximus',gme='Gluteus medius',tfl='Tensor fasciae latae',da='Deltoid, front',dl='Deltoid, side',dp='Deltoid, back',ere='Erector spinae (highlight only)')
F_=lambda s,b='':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf',s)
a=stand(S(),1)[0];a['arms']={k:((q*.50,1.06,.03),(q*.3,0,-1),(q*.45,-.9,.10),(-q*.2,0,1),.1) for k,q in(('L',1),('R',-1))};X,J=pose(B,**a);N_=normals(X,B.Q);z=np.zeros(len(X))
ks=[k for k in D_ if k[:-1] not in OV];A=np.array([D_[k] for k in ks]);own=np.argmax(A,0);names=sorted({NAME[k[:-1]] for k in ks});hue={n:i*.381966%1 for i,n in enumerate(names)}
LG=W_[:,[i for i,b in enumerate(B.bn) if b.startswith(('upperarm','lowerarm','wrist','finger','metac'))]].sum(1)<.3
HO={'Erector spinae (highlight only)':.14,'Rhomboids (highlight only)':.04,'Iliopsoas (highlight only)':.04,'Rectus femoris, top (highlight only)':.14}
def sheet_(views,fn,H=1500,colw=1300,over=None):
    im=Image.new('RGB',(colw*len(views),H+90),'#1A1D22');dr=ImageDraw.Draw(im)
    for vi,(yaw,title) in enumerate(views):
        cam=(0,.93,0,1.02,yaw,3);A2=A;o2=own;kk=ks
        FB=FIB;s_=np.sort(A,0);e=np.minimum(s_[-1],s_[-1]-s_[-2])
        if over:
            for k in over[vi]:
                for s2 in'LR':kk=kk+[k+s2];d_=D_[k+s2];o2=np.where(d_>0,len(kk)-1,o2);e=np.where(d_>0,d_,np.minimum(e,-d_));FB=np.where(d_>0,OF.get(k+s2,FIB),FB)
        XV,QV=X,B.Q
        if yaw==-90:QV=B.Q[(X[B.Q][:,:,0]>.001).all(1)&(X[B.Q][:,:,1]<1.12).all(1)&(LG[B.Q]).all(1)];cam=(0,.55,0,.62,-90,3)
        b=ras(XV,N_,QV,e,FB,z,'out/ch',cam,H);cen=ras(XV,N_,QV,o2.astype(float),z,z,'out/ch',cam,H);oid=np.round(cen[...,7]).astype(int)
        Bm=b[...,0]==1;on=(e_:=b[...,7])>.0022;frac=np.abs(cen[...,7]-oid)<.02;on&=frac&Bm;L=nz(v(-.4,.8,1));lam=np.clip(b[...,1:4]@L,0,1);C=np.ones((H,H,3))*[.102,.114,.133];C[Bm]=(np.array([.62,.68,.74])*(.35+.6*lam)[...,None])[Bm]
        st=strand(b[...,8]);lab={}
        for i,k in enumerate(kk):
            n=NAME[k[:-1]];M_=on&(oid==i)
            if M_.sum()<250:continue
            C[M_]=(np.array(colorsys.hsv_to_rgb(HO.get(n,hue.get(n,.14)),.62,.95))*((.45+.6*lam)*(1+.45*st))[...,None])[M_]
            c=lab.setdefault(n,[]);ys,xs=np.where(M_);c.append((M_.sum(),k[-1],xs,ys))
        im.paste(Image.fromarray((np.clip(C,0,1)*255).astype('u1')).crop(((H-colw)//2,0,(H+colw)//2,H)),(vi*colw,90));dr=ImageDraw.Draw(im);dr.text((vi*colw+colw//2,46),title,font=F_(36,'-Bold'),fill='#fff',anchor='mm')
        pts=[]
        for j,(n,c) in enumerate(lab.items()):
            c=max(c,key=lambda t:t[0]+(0 if yaw else 0));i=np.argmin((c[2]-np.median(c[2]))**2+(c[3]-np.median(c[3]))**2);pts.append((c[3][i],c[2][i]-(H-colw)//2,n))
        pts.sort();mid=colw/2;cols={0:[],1:[]}
        for y,x,n in pts:cols[int(x>mid) if abs(x-mid)>30 else int(len(cols[0])>len(cols[1]))].append([y,x,n])
        # mirrored muscles: move labels to the emptier side
        while abs(len(cols[0])-len(cols[1]))>1 and yaw in(0,180):
            a_=0 if len(cols[0])>len(cols[1]) else 1;i=max(range(len(cols[a_])),key=lambda i:-abs(cols[a_][i][1]-mid)) if 0 else len(cols[a_])//2;p=cols[a_].pop(i);p[1]=colw-p[1];cols[1-a_].append(p)
        for sd in(0,1):
            c=sorted(cols[sd]);n_=len(c);ty=[p[0] for p in c]
            for _ in range(300):
                for i in range(1,n_):
                    g=48-(ty[i]-ty[i-1])
                    if g>0:ty[i]+=g/2;ty[i-1]-=g/2
            for p,t in zip(c,ty):
                tx=vi*colw+(14 if sd==0 else colw-14);tw=dr.textlength(p[2],font=F_(25));ex=tx+(tw+8 if sd==0 else -tw-8)
                dr.line((ex,t+90,vi*colw+p[1],p[0]+90),fill='#FFFFFF',width=2);dr.ellipse((vi*colw+p[1]-5,p[0]+85,vi*colw+p[1]+5,p[0]+95),fill='#fff')
                dr.text((tx,t+90),p[2],font=F_(25),fill='#FFFFFF',anchor='lm' if sd==0 else 'rm')
    im.save(fn)
if __name__=='__main__':
    sheet_([(0,'Front'),(90,'Side'),(180,'Back')],'send/Muscle chart.png')
    sheet_([(0,'Front: hip flexors, neck'),(180,'Back: erector'),(180,'Back: rhomboids'),(-90,'Inside of the leg')],'send/Muscle chart highlights.png',over=[('hf','rft'),('ere',),('rho',),()])
