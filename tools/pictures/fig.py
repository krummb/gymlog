import math,subprocess,sys
from shapely.geometry import Point,Polygon,LineString,box
from shapely.ops import unary_union
from shapely import affinity as A
W='./'
def lerp(a,b,t):return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def dist(a,b):return math.hypot(a[0]-b[0],a[1]-b[1])
def ik(a,b,l1,l2,s):
    d=min(dist(a,b),l1+l2-.01);x=(l1*l1-l2*l2+d*d)/(2*d);h=math.sqrt(max(0,l1*l1-x*x))
    ux,uy=(b[0]-a[0])/dist(a,b),(b[1]-a[1])/dist(a,b)
    return (a[0]+ux*x-uy*h*s,a[1]+uy*x+ux*h*s)
def tube(pts,rs):
    out=[]
    for (p,q),(r1,r2) in zip(zip(pts,pts[1:]),zip(rs,rs[1:])):
        out.append(unary_union([Point(p).buffer(r1,32),Point(q).buffer(r2,32)]).convex_hull if 1 else None)
    return unary_union(out)
def soft(g,r=7):return g.buffer(r,24).buffer(-2*r,24).buffer(r,24) if 0 else g.buffer(r,24).buffer(-r,24)
def spline(P,n=10):
    o=[];N=len(P)
    for i in range(N):
        a,b,c,d=P[i-1],P[i],P[(i+1)%N],P[(i+2)%N]
        for k in range(n):
            t=k/n;o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return Polygon(o).buffer(0)
def place(g,p,ang=0,flip=False):
    if flip:g=A.scale(g,-1,1,origin=(0,0))
    return A.translate(A.rotate(g,ang,origin=(0,0)),*p)
def along(a,b,t0,t1,w):   # rotated box covering a->b between t0,t1
    return LineString([lerp(a,b,t0),lerp(a,b,t1)]).buffer(w,cap_style=2)
def ang(a,b):return math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))
HEAD=spline([(0,-31),(17,-26),(25,-10),(26,-3),(31,6),(26,10),(26,17),(22,27),(10,28),(-2,20),(-14,17),(-25,3),(-25,-13),(-15,-27)])
HEADF=spline([(0,-32),(17,-26),(23,-8),(22,8),(13,26),(0,32),(-13,26),(-22,8),(-23,-8),(-17,-26)])
SHOE=spline([(-13,-9),(-17,4),(-17,17),(-10,22),(10,21),(34,22),(43,18),(38,9),(24,3),(12,-9),(0,-11)])
SOLE=box(-30,15.5,60,40)
SHOEF=spline([(-10,-10),(-14,4),(-17,18),(-10,24),(10,24),(17,18),(14,4),(10,-10)])
def leg(h,k,a,sc=1):
    m=lerp(h,k,.45);c=lerp(k,a,.3);c2=lerp(k,a,.6)
    return soft(tube([h,m,k,c,c2,a],[26*sc,24*sc,17,17.5,14,10]),9)
def arm(s,e,w):return soft(tube([s,lerp(s,e,.4),e,lerp(e,w,.3),w],[15,15.5,11.5,12.5,8]),6)
def shorts(h,k,t=.66,sc=1):
    m=lerp(h,k,.45);g=tube([h,m,lerp(h,k,.95)],[27.5*sc,27*sc,23])
    return g.intersection(unary_union([Point(h).buffer(29),along(h,k,0,t,60)]))
def sleeve(s,e,t=.6):
    g=tube([s,lerp(s,e,.4),lerp(s,e,.95)],[17.5,18,16]);return g.intersection(unary_union([Point(s).buffer(18.5),along(s,e,0,t,40)]))
def side(p):
    """p: hip,sh,head(c,ang),near/far legs [k,a,footang], arms [e,w,handang]; returns ordered parts"""
    h,s=p['hip'],p['sh'];L=[];up=ang(h,s)
    def dl(x,f):
        k,a,fa=x[:3];lg=leg(h,k,a)
        sh=place(SHOE,a,fa,p.get('fflip',False));so=place(SOLE,a,fa,p.get('fflip',False))
        L.append(('skin',lg,f));L.append(('shoe',sh,f));L.append(('sole',sh.intersection(so),f))
    def da(x,f):
        e,w,ha=x[:3];v=(math.cos(math.radians(ha)),math.sin(math.radians(ha)))
        if len(x)>3 and x[3]=='fist':hd=Point(w[0]+v[0]*9,w[1]+v[1]*9).buffer(11.5)
        else:hd=tube([w,(w[0]+v[0]*11,w[1]+v[1]*11),(w[0]+v[0]*25,w[1]+v[1]*25)],[8,9.5,6])
        L.append(('skin',soft(unary_union([arm(s,e,w),hd]),4),f));L.append(('shirt',sleeve(s,e),f))
    if 'farm' in p and not p.get('farmfront'):da(p['farm'],1)
    if 'fleg' in p:dl(p['fleg'],1);L.append(('shorts',shorts(h,p['fleg'][0]),1))
    if p.get('mid'):L.extend(p['mid'])
    hc,ha=p['head'];nk=lerp(s,hc,.15)
    L.append(('skin',soft(unary_union([tube([nk,lerp(s,hc,.75)],[13,12]),place(HEAD,hc,ha,p.get('hflip',False))]),5),0))
    b=p.get('bend',0);n=(-math.sin(math.radians(up)),math.cos(math.radians(up)))
    q=lambda t,o=0:(lerp(h,s,t)[0]+n[0]*(o+b*math.sin(math.pi*t)),lerp(h,s,t)[1]+n[1]*(o+b*math.sin(math.pi*t)))
    T=soft(tube([h,q(.3),q(.7,2),q(.95),q(1.08)],[26,23.5,29,24,16]),10)
    dl(p['nleg'],0)
    L.append(('shirt',T.difference(Point(h).buffer(20)),0))
    pel=T.intersection(along(h,s,-.5,.17,70))
    L.append(('shorts',soft(unary_union([pel,shorts(h,p['nleg'][0])]),4),0))
    if 'narm' in p:da(p['narm'],0)
    return L
def T(g,*a):return A.translate(g,*a)
def db(c,a=0,s=1):
    g=[('metal',box(-15,-4,15,4)),('metal',box(-31,-15,-14,15).buffer(3)),('metal',box(14,-15,31,15).buffer(3))]
    return [(r,place(A.scale(x,s,s,origin=(0,0)),c,a),0) for r,x in g]
# ------------ poses
def sl_rdl(end=True):
    a=(235,433)
    if end:
        h,s=(203,250),(315,222);k=ik(h,a,95,95,-1)
        fk=(110,243);fa=(17,226)
        we=(322,352)
        p=dict(hip=h,sh=s,head=((362,196),22),nleg=(k,a,0),fleg=(fk,fa,78),farm=((326,291),we,90,'fist'),narm=((262,262),(214,232),-160),bend=-2)
        L=db((322,362));L=side(p);L=L[:2]+db((322,363))+L[2:]
        # fist over handle
        L.insert(5,('skin',Point(322,362).buffer(11),1))
        p['anno']=dict(joints=[(s,h,fk,fa)],joints2=[(h,k,a)],arrows=[('arc',(262,122),(400,160),-26)],darrow=((392,300),(392,380)))
    else:
        h,s=(228,246),(232,131);k=(238,340)
        p=dict(hip=h,sh=s,head=((238,78),0),nleg=(k,a,0),fleg=((222,340),(196,428),12),narm=((226,201),(236,262),90,'fist'),bend=0)
        L=side(p)+db((237,272))+[('skin',Point(237,271).buffer(11),0)]
    p['floor']=(455,130,400);return L,p
def ball(end=True):
    if end:
        s,h,a,bc=(150,391),(236,314),(352,291),(372,366);k=ik(h,a,95,95,-1);fa=0
    else:
        s,h,a,bc=(150,391),(260,357),(441,299),(447,366);k=lerp(h,a,.5);fa=-72
    p=dict(hip=h,sh=s,head=((92,392),-90),nleg=(k,a,fa),narm=((212,404),(272,411),2),bend=3)
    B=[('ball',Point(bc).buffer(54),0)]
    p['floor']=(421,40,505);p['bc']=bc
    p['anno']=dict(joints=[(s,h,k,a)],joints2=[],arrows=[('st',(478,352),(440,352),0)] if end else [])
    return B+side(p),p
def lowwalk(end=True):
    h,s=(192,264),(283,193);a=(268,396);k=ik(h,a,95,95,-1);fa=(118,376);fk=ik(h,fa,95,95,-1);w=(208,222);e=ik(s,w,70,62,-1)
    p=dict(hip=h,sh=s,head=((331,160),6),nleg=(k,a,0),fleg=(fk,fa,35),narm=(e,w,150),bend=0)
    p['floor']=(419,90,430);p['anno']=dict(joints=[(s,h,k,a)],joints2=[],arrows=[('st',(385,300),(455,300),0)],level=(120,250,440))
    return side(p),p
def abd(end=True):
    L=[]
    post=[('metal',box(66,40,84,440),0),('metal',box(40,440,130,454).buffer(3),0),('metal',box(40,34,130,46).buffer(3),0),('metal',box(84,402,104,420).buffer(2),0),('metal',Point(108,411).buffer(11),0)]
    c=236;s1,s2=(c-44,146),(c+44,146);h1,h2=(c-18,258),(c+20,258)
    k1,a1=(c-20,348),(c-20,432)
    th=math.radians(33 if end else 6);v=(math.sin(th),math.cos(th));k2=(h2[0]+90*v[0],h2[1]+90*v[1]);a2=(k2[0]+86*v[0],k2[1]+86*v[1])
    L+=post
    lg1=leg(h1,k1,a1,.9);lg2=leg(h2,k2,a2,.9)
    L+=[('skin',lg1,0),('shoe',place(SHOEF,a1),0),('sole',place(SHOEF,a1).intersection(place(box(-30,18,30,40),a1)),0)]
    ank=lerp(k2,a2,.9);L+=[('cable',LineString([(112,421),ank]).buffer(1.6),0)]
    L+=[('skin',lg2,0),('shoe',place(SHOEF,a2,-33 if end else -4),0),('sole',place(SHOEF,a2,-33 if end else -4).intersection(place(box(-30,18,30,40),a2,-33 if end else -4)),0),('cuff',along(k2,a2,.8,.98,14).buffer(1),0)]
    L+=[('skin',soft(unary_union([tube([(c,140),(c,104)],[13,12]),place(HEADF,(c,82))]),4),0)]
    tor=spline([(c-14,124),(c-40,130),(c-56,146),(c-44,180),(c-37,215),(c-41,246),(c,252),(c+41,246),(c+37,215),(c+44,180),(c+56,146),(c+40,130),(c+14,124),(c,130)])
    pel=unary_union([spline([(c-39,232),(c,236),(c+39,232),(c+44,262),(c+10,284),(c-10,284),(c-44,262)]),shorts(h1,k1,.68,.92),shorts(h2,k2,.68,.92)])
    L+=[('shirt',tor,0),('shorts',soft(pel,3),0)]
    e1,w1=(156,204),(96,190);e2,w2=(330,188),(284,224)
    L+=[('skin',soft(unary_union([arm(s1,e1,w1),tube([w1,(76,187)],[9,12])]),4),0),('shirt',sleeve(s1,e1,.62),0),('skin',soft(unary_union([arm(s2,e2,w2),tube([w2,(271,229)],[8,10])]),4),0),('shirt',sleeve(s2,e2,.62),0)]
    p=dict(floor=(458,30,440),anno=dict(joints=[(h2,k2,a2)],joints2=[],arrows=[('arc',(330,446),(425,372),22)] if end else []),hip=h2,sh=s2,nleg=(k2,a2,0))
    return L,p
POSES=dict(db_sl_rdl=sl_rdl,ball_leg_curl=ball,cable_hip_abduction=abd,low_walk=lowwalk)
# worked muscles as (geometry) per pose
def musc(n,p):
    h=p['hip'];k,a=p['nleg'][:2]
    def off(a_,b_,t,o):
        q=lerp(a_,b_,t);d=dist(a_,b_);return (q[0]-(b_[1]-a_[1])/d*o,q[1]+(b_[0]-a_[0])/d*o)
    def m(a_,b_,t0,t1,o,r):return tube([off(a_,b_,t0,o),off(a_,b_,(t0+t1)/2,o),off(a_,b_,t1,o)],[r*.45,r,r*.4])
    if n=='db_sl_rdl':return [m(h,k,.15,.95,13,11),Point(h[0]-12,h[1]+2).buffer(17)]
    if n=='ball_leg_curl':return [m(h,k,.1,.8,13,12),m(k,a,.22,.7,7,8),Point(h[0]+2,h[1]+14).buffer(15)]
    if n=='low_walk':return [m(h,k,.1,.95,-12,12),Point(h[0]-12,h[1]+4).buffer(17)]
    return [Point(h[0]+18,h[1]-4).buffer(15),m(h,k,-.05,.5,-17,9)]
LAB=dict(db_sl_rdl=[((258,226),(230,120),'flat back','m'),((203,262),(70,330),'hips level','m'),((322,376),(395,430),'opposite hand','m')],
 ball_leg_curl=[((238,304),(150,235),'hips stay up','m'),((352,312),(425,262),'heels pull','m'),((150,412),(120,462),'back on floor','m')],
 cable_hip_abduction=[((236,190),(395,120),'stand tall','m'),((352,425),(415,330),'lead with heel','m'),((96,411),(170,488),'low pulley','m')],
 low_walk=[((235,212),(140,140),'flat back','m'),((284,300),(420,350),'knees bent','m'),((331,130),(390,85),'head stays level','m')])
STY=dict(
 A=dict(skin='#C6C8CD',skin2='#B4B7BE',shirt='#24335E',shirt2='#1D2A4F',shorts='#3C9189',shorts2='#2F7770',shoe='#24335E',sole='#FFFFFF',metal='#CDD1DC',ball='#CDD1DC',cable='#7C88A8',cuff='#24335E',ink='#14264A',sw=3.6),
 B=dict(skin='#FFFFFF',skin2='#FFFFFF',shirt='#FFFFFF',shirt2='#FFFFFF',shorts='#C9C9C9',shorts2='#B5B5B5',shoe='#FFFFFF',sole='#FFFFFF',metal='#ECECEC',ball='#F2F2F2',cable='#222',cuff='#C9C9C9',ink='#222222',sw=3.4,bg='#FFFFFF'),
 C=dict(skin='#F2C194',skin2='#DBA677',shirt='#00B0AE',shirt2='#008E8D',shorts='#4A4C43',shorts2='#33352E',shoe='#2D6E8E',sole='#FFFFFF',metal='#8FA3AD',ball='#F5B93F',cable='#5F6F77',cuff='#2D6E8E',ink='#EAF4F3',sw=2.2,bg='#EAF4F3'),
 D=dict(skin='#C9CBCE',skin2='#AEB1B5',shirt='#BABDC1',shirt2='#A0A3A8',shorts='#A7AAAF',shorts2='#8F9297',shoe='#85898F',sole='#D8DADD',metal='#7D828A',ball='#D5D8DC',cable='#555',cuff='#6b6f75',ink='#5B6068',sw=2.4))
def d(g):
    gs=[g] if g.geom_type=='Polygon' else [x for x in getattr(g,'geoms',[]) if x.geom_type=='Polygon']
    return ' '.join('M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in r.coords)+'Z' for q in gs for r in [q.exterior,*q.interiors])
def body(L,s):
    o=''
    for r,g,f in L:
        if g.is_empty:continue
        c=s.get(r+'2' if f else r,s[r])
        if r=='sole':o+=f'<path d="{d(g)}" fill="{c}" stroke="{s["ink"]}" stroke-width="{s["sw"]*.5}"/>'
        else:o+=f'<path d="{d(g)}" fill="{c}" stroke="{s["ink"] if r!="cable" else c}" stroke-width="{s["sw"] if r!="cable" else 1}" stroke-linejoin="round"/>'
    return o
def arrow(k,a,b,bow,col,halo,w=9,double=False):
    m=lerp(a,b,.5);D=dist(a,b);n=(-(b[1]-a[1])/D,(b[0]-a[0])/D);c=(m[0]+n[0]*bow*2,m[1]+n[1]*bow*2)
    pts=[((1-t)**2*a[0]+2*t*(1-t)*c[0]+t*t*b[0],(1-t)**2*a[1]+2*t*(1-t)*c[1]+t*t*b[1]) for t in [i/30 for i in range(31)]]
    hl=w*2.1
    def headp(tip,prev):
        q=math.atan2(tip[1]-prev[1],tip[0]-prev[0]);u=(math.cos(q),math.sin(q));bs=(tip[0]-u[0]*hl,tip[1]-u[1]*hl)
        return Polygon([tip,(bs[0]-u[1]*hl*.62,bs[1]+u[0]*hl*.62),(bs[0]+u[1]*hl*.62,bs[1]-u[0]*hl*.62)])
    ln=LineString(pts);cut=lambda l,x,y:LineString([l.interpolate(x+(l.length-x-y)*i/20) for i in range(21)])
    ip=lambda x:(ln.interpolate(x).x,ln.interpolate(x).y)
    g=[cut(ln,hl*.8 if double else 0,hl*.8).buffer(w/2,cap_style=2),headp(b,ip(ln.length-hl))]
    if double:g.append(headp(a,ip(hl)))
    g=unary_union(g);return f'<path d="{d(g)}" fill="{col}" stroke="{halo}" stroke-width="3" paint-order="stroke" stroke-linejoin="round"/>'
def joints(an):
    o=''
    for j in an['joints']+an['joints2']:
        P=' '.join(f'{x:.1f},{y:.1f}' for x,y in j)
        o+=f'<polyline points="{P}" fill="none" stroke="#fff" stroke-width="6"/><polyline points="{P}" fill="none" stroke="#149A7C" stroke-width="2.6"/>'
    for j in an['joints']+an['joints2']:
        for x,y in j:o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7.5" fill="#149A7C" stroke="#fff" stroke-width="3"/>'
    return o
def arrows(an,col,halo,w=9):
    o=''.join(arrow(k,a,b,bw,col,halo,w) for k,a,b,bw in an['arrows'])
    if 'darrow' in an:o+=arrow('st',*an['darrow'],0,col,halo,w,True)
    return o
def floor(p,c,w=2.5,dash=''):
    y,a,b=p['floor'];return f'<line x1="{a}" y1="{y+2}" x2="{b}" y2="{y+2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {dash}/>'
def level(an,c):
    if 'level' not in an:return ''
    y,a,b=an['level'];return f'<line x1="{a}" y1="{y}" x2="{b}" y2="{y}" stroke="{c}" stroke-width="3" stroke-dasharray="9 7"/>'
def draw(n,k):
    f=POSES[n];L,p=f();an=p['anno'];s=STY[k[0]];o=''
    if k=='A':o=body(L,s)+joints(an)+level(an,'#149A7C')+arrows(an,'#14917A','#fff')
    if k=='A2':
        gh='' if n=='low_walk' else f'<g opacity=".32">{body(f(False)[0],s)}</g>'
        o=gh+body(L,s)+level(an,'#149A7C')+arrows(an,'#14917A','#fff')
    if k=='B':o=floor(p,'#222')+body(L,s)+level(an,'#E2574C')+arrows(an,'#E2574C','#fff',6)
    if k=='C':
        o=floor(p,'#8AA5A5',2,'stroke-dasharray="6 5"')+body(L,s)+level(an,'#E07A2F')
        for a,b,t,_ in LAB[n]:
            tw=len(t)*9.6;x=min(max(b[0],tw/2+8),492-tw/2);dn=b[1]>a[1]
            o+=f'<line x1="{a[0]}" y1="{a[1]}" x2="{x}" y2="{b[1]-19 if dn else b[1]+7}" stroke="#5F6F77" stroke-width="1.8"/><circle cx="{a[0]}" cy="{a[1]}" r="3.5" fill="#5F6F77"/><text x="{x}" y="{b[1]}" font-size="21" text-anchor="middle" font-family="DejaVu Sans,Arial" textLength="{tw}" fill="#3B464B">{t}</text>'
    if k=='D':
        al=unary_union([g for r,g,_ in L if r in('skin','shirt','shorts')])
        M=unary_union([x.buffer(5).buffer(-5) for x in [unary_union(musc(n,p))]]).intersection(al.buffer(-2)).difference(unary_union([g for _,g,_ in L[-2:]]))
        o=floor(p,'#9A9EA5')+body(L,s)+f'<defs><filter id="b" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4.5"/></filter></defs><path d="{d(M)}" fill="#E0362C" opacity=".88" filter="url(#b)"/>'+arrows(an,'#4A4F57','#fff',7)
    # fit
    allg=unary_union([g for _,g,_ in L]+([g for _,g,_ in f(False)[0]] if k=='A2' and n!='low_walk' else []))
    b=list(allg.bounds)
    pts=[q for _,a_,b_,_ in an['arrows'] for q in(a_,b_)]+list(an.get('darrow',()))
    if k=='C':pts=[(6,100),(494,494)]
    for x,y in pts:b=[min(b[0],x-14),min(b[1],y-14),max(b[2],x+14),max(b[3],y+14)]
    S=max(b[2]-b[0],b[3]-b[1])+26;cx,cy=(b[0]+b[2])/2,(b[1]+b[3])/2
    vb=f'{cx-S/2:.1f} {cy-S/2:.1f} {S:.1f} {S:.1f}'
    bg=f'<rect x="{cx-S/2}" y="{cy-S/2}" width="{S}" height="{S}" fill="{s["bg"]}"/>' if 'bg' in s else ''
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}" width="500" height="500">{bg}{o}</svg>'
    fn=f'{W}out/{k}_{n}';open(fn+'.svg','w').write(svg);subprocess.run(['rsvg-convert',fn+'.svg','-o',fn+'.png'],check=True)
if __name__=='__main__':
    import os;os.makedirs(W+'out',exist_ok=True)
    for n in POSES:
        for k in('A','A2','B','C','D'):draw(n,k)
    from PIL import Image,ImageDraw,ImageFont
    F=lambda s,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans'+('-Bold' if b else '')+'.ttf',s)
    G='/home/claude/krummb/gymlog/img/'
    N=dict(A='A  Match the GPT set',A2='B  GPT set + start position',B='C  Clean line drawing',C='D  Flat colour + labels',D='E  Muscle map')
    for k in N:
        c=Image.new('RGB',(1080,1390),'#fff');dr=ImageDraw.Draw(c);dr.text((30,24),N[k],font=F(46),fill='#14264A')
        dr.rectangle((540,100,1080,1180),fill='#14161A')
        for i,n in enumerate(('db_sl_rdl','cable_hip_abduction','ball_leg_curl','low_walk')):
            a=Image.open(f'{W}out/{k}_{n}.png').convert('RGBA').resize((510,510),Image.LANCZOS);c.paste(a,(15+i%2*540,115+i//2*540),a)
        dr.rectangle((0,1180,1080,1390),fill='#14161A')
        dr.text((30,1196),'Thumbnails: 3 you have now, then 4 new',font=F(26,0),fill='#E6E6E6')
        for i,f in enumerate([G+'db_rdl-1.webp',G+'goblet_squat-1.webp',G+'childs_pose-1.webp']+[f'{W}out/{k}_{n}.png' for n in POSES]):
            x=24+i*149;dr.rectangle((x,1244,x+136,1380),fill='#1A1D22',outline='#4A4F58',width=2)
            a=Image.open(f).convert('RGBA').resize((132,132),Image.LANCZOS);c.paste(a,(x+2,1246),a)
        c.save(f"{W}style_{N[k][0]}.png")
    im=Image.new('RGB',(5*640,824))
    for i,k in enumerate('ABCDE'):im.paste(Image.open(f'{W}style_{k}.png').resize((636,819)),(i*640,0))
    im.save(W+'all.png')
