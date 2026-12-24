import numpy as np,sys,pickle,subprocess,io
sys.path.insert(0,'.')
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from clay import clay,sm
from body import CAM,proj,v,POSE
import fig
from shapely.geometry import LineString
import os
J=pickle.load(open('out/J.pkl','rb')) if os.path.exists('out/J.pkl') else {};Z=1040
NM=('db_sl_rdl','cable_hip_abduction','ball_leg_curl','copenhagen_short')
buf=lambda n:np.fromfile(f'out/{n}.buf','<f4').reshape(Z,Z,12)
def svg(o,bg=''):
    return Image.open(io.BytesIO(subprocess.run(['rsvg-convert','-w',str(Z),'-h',str(Z)],input=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 500" width="500" height="500">{bg}{o}</svg>'.encode(),capture_output=True,check=True).stdout)).convert('RGBA')
def arr(n,col,halo='none',w=8):
    P=lambda *a:proj(a,CAM[n]);A=fig.arrow
    if n=='db_sl_rdl':return A('',P(.05,1.66,0),P(.52,1.40,0),-20,col,halo,w)+A('',P(.62,.72,0),P(.62,.38,0),0,col,halo,w,True)
    if n=='ball_leg_curl':return A('',P(1.0,-.10,0),P(.62,-.10,0),0,col,halo,w)
    if n=='cable_hip_abduction':
        a,b=J[n+'_0']['aL'],J[n]['aL'];return A('',P(a[0]+.10,.0,.1),P(b[0]+.10,b[1]-.04,.1),16,col,halo,w)
    return A('',P(-.02,.05,.1),P(-.02,.25,.1),0,col,halo,w)
def bgim(c,c2=None):
    if not c2:return Image.new('RGBA',(Z,Z),c)
    y,x=np.mgrid[0:Z,0:Z]/Z-.5;t=np.clip(np.hypot(x,y)*1.45,0,1)[...,None];a=np.array(Image.new('RGB',(1,1),c).getpixel((0,0)));b=np.array(Image.new('RGB',(1,1),c2).getpixel((0,0)))
    return Image.fromarray((a*(1-t)+b*t).astype('u1')).convert('RGBA')
im8=lambda a:Image.fromarray((np.clip(a,0,1)*255).astype('u1'))
def ghost(n):return n!='copenhagen_short'
def F(n):
    o=bgim('#FBFAF7','#E4E2DD')
    if ghost(n):
        g=clay(n+'_0');m=buf(n+'_0')[...,0];g[...,3]=np.where((m>0)&(m<9),.26,0);o.alpha_composite(im8(g))
    o.alpha_composite(im8(clay(n)));o.alpha_composite(svg(arr(n,'#22303F')));return o
def edges(b,d=.03,nt=.55):
    m,z,N=b[...,0],b[...,4],b[...,1:4];m=np.where(m==9,0,m);z=np.where(m==0,9,z);e=np.zeros(m.shape)
    for ax in(0,1):
        k=2;e=np.maximum(e,(np.abs(np.roll(z,k,ax)-z)>d)|(np.roll(m,k,ax)!=m)|((np.roll(N,k,ax)*N).sum(-1)<nt)&(m>0))
    return e
def blur(a,r):return np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype('u1')).filter(ImageFilter.GaussianBlur(r)))/255.
def Gx(n):
    b=buf(n);m=b[...,0];nz=np.clip(b[...,3],0,1);o=np.asarray(bgim('#12305A','#050B1A').convert('RGB'))/255.
    def layer(o,b,s):
        m=b[...,0];nz=np.clip(b[...,3],0,1);rim=(1-nz)**1.8
        B=(m==1)[...,None];Q=((m>1)&(m<9))[...,None]
        cb=np.array([.35,.80,1.])*(.13+.95*rim)[...,None];cq=np.array([.55,.65,.80])*(.10+.55*rim)[...,None]
        return np.where(B,o*(1-.35*s)+cb*s,np.where(Q,o*(1-.3*s)+cq*s,o))
    if ghost(n):o=layer(o,buf(n+'_0'),.28)
    o=layer(o,b,1.)
    w1,w2=b[...,7],b[...,8]*(1-b[...,7]);sh=(.62+.55*nz)
    o=o*(1-.9*w1[...,None])+w1[...,None]*np.array([1,.36,.16])*sh[...,None];o=o*(1-.7*w2[...,None])+.75*w2[...,None]*np.array([1,.74,.25])*sh[...,None]
    o=o+blur(w1,22)[...,None]*np.array([.75,.22,.06])+blur(w2,16)[...,None]*np.array([.28,.17,.03])
    e=im8(o).convert('RGBA');e.alpha_composite(svg(arr(n,'#FFFFFF')));return e
def light(b):
    L=np.array([-.5,.95,.7]);L/=np.linalg.norm(L);N=b[...,1:4]
    return np.clip(.30+.12*N[...,1]+.65*np.clip(N@L,0,1)*(.35+.65*b[...,6]),0,1)*(.45+.55*b[...,5])
def H(n):
    b=buf(n);m=b[...,0];N=b[...,1:4];l=light(b);y,x=np.mgrid[0:Z,0:Z].astype(float)
    ph=(y*.8+x*.45-75*N[...,1]-30*N[...,0])/10.5;tri=np.abs(ph%1-.5)*2
    dk=np.clip(1.0-l*1.18,0,1);ink=sm(-.12,.12,dk*1.15-tri)*(dk>.07)
    ph2=(y*.8-x*.6)/10.5;ink=np.maximum(ink,sm(-.1,.1,(dk-.55)*1.7-np.abs(ph2%1-.5)*2))
    obj=(m>0)&(m<9);fl=m==9;fs=np.clip((1-b[...,5])*.7+(1-b[...,6])*.42,0,1);fi=sm(-.1,.1,fs*.9-np.abs((y/9.)%1-.5)*2)
    e=blur(edges(b).astype(float),1.0);pap=np.array([.965,.94,.88]);ic=np.array([.10,.13,.20]);o=np.ones((Z,Z,3))*pap
    if ghost(n):
        g=blur(edges(buf(n+'_0'),.05,-1).astype(float),.8)*((x+y)%16<9);o=o*(1-.45*g[...,None])+ic*.45*g[...,None]
    o[obj]=np.array([.99,.975,.94]);
    w1,w2=b[...,7:8],b[...,8:9]*(1-b[...,7:8]);o=o*(1-w1)+w1*np.array([.91,.29,.22]);o=o*(1-w2)+w2*np.array([.97,.72,.52])
    k=np.where(obj,ink,np.where(fl,fi*.75,0));k=np.maximum(k,e)[...,None];o=o*(1-k)+ic*k
    q=im8(o).convert('RGBA');q.alpha_composite(svg(arr(n,'#1A2133',w=6)));return q
def I(n):
    b=buf(n);m=b[...,0];l=light(b);C=lambda h:np.array([int(h[i:i+2],16)/255 for i in(1,3,5)])
    bgc={'db_sl_rdl':'#F6C445','cable_hip_abduction':'#7CC6C3','ball_leg_curl':'#F3A58C','copenhagen_short':'#A9B8EA'}[n]
    o=np.ones((Z,Z,3))*C(bgc)
    if ghost(n):g=buf(n+'_0')[...,0];o[(g>0)&(g<9)]=C(bgc)*.55+.45
    f=m==9;o[f&(b[...,5]*(.45+.55*b[...,6])<.62)]*=.80
    def tone(hi,mid,lo):return np.where((l>.60)[...,None],C(hi),np.where((l>.33)[...,None],C(mid),C(lo)))
    o=np.where((m==1)[...,None],tone('#3B4A7A','#2A3560','#1C2445'),o);o=np.where(((m==2)|(m==3))[...,None],tone('#FFFFFF','#E6E4E0','#BDBBB9'),o);o=np.where((m==4)[...,None],tone('#FFF6E4','#F6E3C2','#D9BE95'),o)
    w1,w2=(b[...,7]>.5)[...,None],((b[...,8]>.5)&(b[...,7]<=.5))[...,None]
    o=np.where(w1,tone('#FF6A4D','#EE4632','#C22F26'),o);o=np.where(w2,tone('#FFC98F','#F5A765','#D08342'),o)
    q=im8(o).convert('RGBA');q.alpha_composite(svg(arr(n,'#1C2445')));return q
def Jp(n):
    base,hi=('#10202E','#FF5A3C');W='#F7F4EC';D='#A9B3B8';wide=n in('ball_leg_curl',)
    fr=[n+'_0',n] if ghost(n) else [n];cx,cy,_,hh=CAM[n][:4]
    out=f'<rect width="500" height="500" fill="{base}"/>'
    for i,f in enumerate(fr):
        j=J[f];cam=(cx,cy,0,1,0,0);p=lambda q:np.array(proj(q,cam))
        o='';ln=lambda a,b,w,c:f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
        pl=lambda P,w,c:f'<polyline points="{" ".join(f"{a[0]:.1f},{a[1]:.1f}" for a in P)}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
        g=0;fy=proj((0,-.02,0),cam)[1];o+=ln((proj((cx-.85,0,0),cam)[0],fy),(proj((cx+.85,0,0),cam)[0],fy),4,'#5C7280')
        if n[0]=='c' and n[1]=='a':
            a,q=p((-.68,2,0)),p((-.68,0,0));o+=ln(a,q,9,'#5C7280')+ln(p((-.62,.13,0)),p(j['aL']),3,D)
        if n[0]=='b':
            c=p((.95 if f[-1]=='0' else .68,.275,0));o+=f'<circle cx="{c[0]}" cy="{c[1]}" r="66" fill="#F5B93F"/>'
        if n[:3]=='cop':o+=ln(p((.36,.47,0)),p((.62,.47,0)),18,'#5C7280')+ln(p((.49,.45,0)),p((.49,0,0)),9,'#5C7280')
        side_=n in('db_sl_rdl','ball_leg_curl');far='L'
        def toe(s):
            a=p(j['a'+s]);return a+(np.array({'db_sl_rdl':(32,4) if s=='R' or f[-1]=='0' else (8,32),'ball_leg_curl':(10,-32) if f[-1]=='0' else (32,3),'cable_hip_abduction':(0,14),'copenhagen_short':(12,8)}[n]))
        def limb(s,c):return pl([p(j['h'+s]),p(j['k'+s]),p(j['a'+s]),toe(s)],25,c)
        def arm(s,c):return pl([p(j['s'+s]),p(j['e'+s]),p(j['f'+s])],18,c)
        if side_:o+=arm('L',D)+limb('L',D)
        hp=p(j['hip']);sh=(p(j['sL'])+p(j['sR']))/2
        if side_:o+=ln(hp,sh,46,W)
        else:
            Q=[p(j['sL']),p(j['sR']),p(j['hR']),p(j['hL'])];o+=limb('L',W)+limb('R',W)+f'<path d="M{" L".join(f"{a[0]:.1f} {a[1]:.1f}" for a in Q)}Z" fill="{W}" stroke="{W}" stroke-width="20" stroke-linejoin="round"/>'+arm('R',W)+arm('L',W)
        if side_:o+=limb('R',W)
        hd=p(j['head']);o+=f'<circle cx="{hd[0]:.1f}" cy="{hd[1]:.1f}" r="27" fill="{W}"/>'
        if side_:o+=arm('R',base).replace('18"','25"')+arm('R',W) if n[0]=='d' else arm('R',W)
        if n[0]=='d':c=p(j['fL']);o+=ln(c-[15,0],c+[15,0],6,'#F5B93F')+ln(c-[19,8],c-[19,-8],13,'#F5B93F')+ln(c+[19,-8],c+[19,8],13,'#F5B93F')
        if f==n:
            def off(a,b,t0,t1,k,w):d=(b-a);u=np.array([-d[1],d[0]])/np.hypot(*d);return ln(a+d*t0+u*k,a+d*t1+u*k,w,hi)
            s='R' if side_ else 'L';h,k=p(j['h'+s]),p(j['k'+s])
            o+={'db_sl_rdl':off(h,k,-.05,.8,6,14)+f'<circle cx="{h[0]-6}" cy="{h[1]}" r="17" fill="{hi}"/>','ball_leg_curl':off(h,k,0,.85,6,14)+f'<circle cx="{h[0]+4}" cy="{h[1]+5}" r="17" fill="{hi}"/>','cable_hip_abduction':off(h,k,-.22,.2,-15,17),'copenhagen_short':off(h,k,.05,.8,6,13)}[n]
        sc,tx,ty={'db_sl_rdl':[(.62,-75,95),(.62,205,95)],'cable_hip_abduction':[(.60,-28,90),(.60,215,90)],'ball_leg_curl':[(.72,70,-60),(.72,70,185)],'copenhagen_short':[(.95,12,10)]}[n][i]
        out+=f'<g transform="translate({tx} {ty}) scale({sc})">{o}</g>'
    if len(fr)>1:
        for t,(x,y) in zip('12',[(34,52),(284,52)] if n!='ball_leg_curl' else [(34,52),(34,297)]):out+=f'<circle cx="{x}" cy="{y-9}" r="19" fill="#F5B93F"/><text x="{x}" y="{y}" font-size="25" font-weight="bold" font-family="DejaVu Sans" text-anchor="middle" fill="{base}">{t}</text>'
    return svg(out)
N={'F':('3D sculpture',F),'G':('X-ray glow',Gx),'H':('Anatomy engraving',H),'I':('Bold poster',I),'J':('Two-step pictogram',Jp)}
T={'db_sl_rdl':'DB Single-Leg RDL','cable_hip_abduction':'Cable Hip Abduction','ball_leg_curl':'Ball Leg Curl','copenhagen_short':'Copenhagen (short)'}
FT=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
if __name__=='__main__':
    al=Image.new('RGB',(5*640,860))
    for i,(k,(t,f)) in enumerate(N.items()):
        c=Image.new('RGB',(1080,1450),'#14161A');d=ImageDraw.Draw(c);d.text((30,22),f'{k}  {t}',font=FT(46),fill='#fff')
        for q,n in enumerate(NM):
            a=f(n).convert('RGB');a.save(f'out/{k}_{n}.png');x,y=15+q%2*530,100+q//2*575
            c.paste(a.resize((520,520),Image.LANCZOS),(x,y));d.text((x+4,y+526),T[n],font=FT(25,0),fill='#D5D8DD')
            c.paste(a.resize((132,132),Image.LANCZOS),(440+q*150,1285))
        d.text((30,1320),'Size on the\nToday screen:',font=FT(28,0),fill='#D5D8DD')
        c.save(f'style_{k}.png');al.paste(c.resize((636,854)),(i*640,0))
    al.save('all.png')
