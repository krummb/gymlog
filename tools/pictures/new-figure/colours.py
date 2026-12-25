import sys
from pilot import *
OVER={'wrist_curl','bench_press'};FORCE=set();DEP=set()
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
# palette: body tint, base/rim/lambert, line colour, equipment
PAL={'blue':dict(b=hx('#59CCFF'),k=(.17,.80,.17),ln=hx('#A9D4F5'),gf=hx('#5E8FBF'),st=hx('#CCDDEE'),sk=(.16,.50,.34)),
 'alpha':dict(b=hx('#59CCFF'),k=(.27,.62,.24),ln=hx('#5C9FD6'),gf=hx('#6FA6D6'),st=hx('#C3CCD8'),sk=(.22,.40,.36)),
 'grey':dict(b=hx('#D3DCE6'),k=(.20,.62,.22),ln=hx('#B9C2CC'),gf=hx('#8C96A3'),st=hx('#E8C98F'),sk=(.12,.34,.30))}
def comp(n,bg,pal,ba):
    c=PAL[pal];b,q=load(n,1);o=bg.copy();B=b[...,0]==1;Q=(q[...,0]>1)&(q[...,0]<9);fz=lambda b,B:np.where(B,b[...,4],9.);zb,zq=fz(b,B),fz(q,Q)
    mix=lambda o,a,col:o*(1-a[...,None])+a[...,None]*col
    fl=b[...,0]==9;sha=np.where(fl,(1-b[...,5])*.6+(1-b[...,6])*.25,0);o=mix(o,.5*np.clip(sha,0,1),np.zeros(3))
    gl=None
    if n not in HOLD:
        b0,q0=load(n,0);B0=b0[...,0]==1;Q0=(q0[...,0]>1)&(q0[...,0]<9);gl=np.zeros(B.shape);gf=np.zeros(B.shape)
        for x0,M0,x1,M1 in((b0,B0,b,B),(q0,Q0,q,Q)):
            mv=blur((M0&(~M1|(np.abs(x0[...,4]-x1[...,4])>.012))).astype(float),5)>.5;y=x0.copy();y[...,0]=M0
            if n not in DEP:y[...,4]=0;y[...,1:4]=[0,0,1]
            gl=np.maximum(gl,edges(y,.012 if n in DEP else .04,-1)*(blur(mv.astype(float),4)>.35));gf=np.maximum(gf,(mv&M0)*(.35+.65*(1-np.clip(x0[...,3],0,1))))
        gl=np.clip(blur(gl,2.2)*2.6,0,1);o=mix(o,gf*.5,c['gf']);o=mix(o,.95*gl,c['ln'])
    L=nz(v(-.5,.95,.7));Bf=B.astype(float);S_=np.clip(b[...,1:4]@nz(v(-.5,.8,.75)),0,1)*Bf
    hp=lambda r:S_-blur(S_,r)/np.maximum(blur(Bf,r),.02)      # local relief: brings out collarbones, muscle edges, back groove
    DET=np.where(B,np.clip(1+.55*hp(9)+.42*hp(26),.62,1.45),1.)
    def shp(o,x,M,col,k,a):
        nn=np.clip(x[...,3],0,1);lam=np.clip(x[...,1:4]@L,0,1);t=k[0]+k[1]*(1-nn)**1.8+k[2]*lam
        if x is b:t=np.where(t>.72,.72+(t-.72)*.75,t)*DET
        cc=np.clip(col*t[...,None],0,1);M=np.clip(blur(M.astype(float),.7),0,1)*a;return mix(o,M,cc)
    qb=Q&(zq>=zb);qf=Q&(zq<zb)
    o=shp(o,q,qb|(qf&~B),c['st'],c['sk'],.96);o=shp(o,b,B,c['b'],c['k'],ba);sm_=np.clip(b[...,9],0,1)*B;o=mix(o,sm_*.97,np.clip(np.array([.36,.42,.51])*(.50+.55*np.clip(b[...,1:4]@L,0,1)+.45*(1-np.clip(b[...,3],0,1))**1.8)[...,None],0,1))
    w1=b[...,7]*B;w2=b[...,8]*(1-b[...,7])*B;sh=(.66+.42*np.clip(b[...,3],0,1))[...,None]
    g=np.clip(blur(w1,16)*.35,0,1);o=mix(o,g*(1-w1),np.array([1,.42,.14]))
    o=mix(o,w1*.95,np.clip(np.array([1,.40,.13])*sh,0,1));o=mix(o,w2*.93,np.clip(np.array([1,.78,.24])*sh,0,1))
    o=shp(o,q,qf&B,c['st'],c['sk'],.45)
    if gl is not None:
        fr=blur((np.minimum(fz(b0,B0),fz(q0,Q0))<np.minimum(zb,zq)-.02).astype(float),3);fr=np.ones_like(fr) if n in FORCE else fr;o=mix(o,gf*fr*(.40 if n in DEP else 0),c['gf']);o=mix(o,gl*fr*(.85 if n in OVER else 0),c['ln'])
    return o
def flat(h):return np.ones((1040,1040,3))*hx(h)
def rgba(n,pal,ba=.96):
    k=comp(n,flat('#000000'),pal,ba);w=comp(n,flat('#FFFFFF'),pal,ba);a=np.clip(1-(w-k).mean(-1),0,1);c=np.where(a[...,None]>.003,k/np.maximum(a,.003)[...,None],0)
    e=im8(np.dstack([np.clip(c,0,1),a]));e.alpha_composite(svg(AR[n](P[n][1],n).replace('#FFFFFF','#3FA0EA').replace('#0A1730','none')));return e
def opaque(n,pal,h,h2,ba=.95):
    bg=np.asarray(bgim(h,h2).convert('RGB'))/255.;e=im8(comp(n,bg,pal,ba)).convert('RGBA');e.alpha_composite(svg(AR[n](P[n][1],n)));return e
OPT=[('1','Transparent',lambda n:rgba(n,'alpha')),('2','App grey, blue figure',lambda n:opaque(n,'blue','#1A1D22','#1A1D22')),('3','App grey, neutral figure',lambda n:opaque(n,'grey','#1A1D22','#1A1D22'))]
if __name__=='__main__':
    F=lambda s,b='-Bold':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf',s)
    al=Image.new('RGB',(3*720,1160))
    for i,(k,t,f) in enumerate(OPT):
        im={n:f(n) for n in P}
        for n in P:im[n].save(f'out/C{k}_{n}.png')
        c=Image.new('RGB',(1080,1740),'#14161A');d=ImageDraw.Draw(c);d.rectangle((0,910,1080,1740),fill='#FFFFFF')
        d.text((24,18),f'{k}  {t}',font=F(42),fill='#fff')
        for m,(y0,tx,alt,ln) in enumerate(((90,'#E6E6E6','#1A1D22','#4A4F58'),(960,'#000000','#EDEDED','#A0A0A0'))):
            d.text((24,y0-(8 if m==0 else 28)),'Dark mode' if m==0 else 'Light mode',font=F(26,''),fill=tx);y=y0+(35 if m==0 else 20)
            for j,n in enumerate(('db_sl_rdl','bench_press')):
                d.rectangle((15+j*530,y,15+j*530+520,y+520),fill=alt,outline=ln,width=2);a=im[n].resize((516,516),Image.LANCZOS);c.paste(a,(17+j*530,y+2),a)
            for j,n in enumerate(P):
                x=24+j*208;d.rectangle((x,y+540,x+180,y+720),fill=alt,outline=ln,width=2);a=im[n].resize((176,176),Image.LANCZOS);c.paste(a,(x+2,y+542),a)
        c.save(f'pilot/Colour {k}.png');al.paste(c.resize((720,1160)),(i*720,0))
    al.save('col.png')
