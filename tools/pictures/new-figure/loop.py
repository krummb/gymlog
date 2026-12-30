"""Short loop between start and end of an exercise: python3 loop.py name [frames]"""
from extra import *
from PIL import Image
import os,time
def lerp(a,b,t):
    if a is None or b is None:return b if t>.5 else a
    if isinstance(a,dict):return {k:lerp(a.get(k),b.get(k),t) for k in b}
    if isinstance(a,(tuple,list)) and isinstance(b,(tuple,list)):
        r=[lerp(x,y,t) for x,y in zip(a,b)];return tuple(r) if isinstance(a,tuple) else r
    if isinstance(a,(str,bool)):return b
    try:return (1-t)*np.asarray(a,float)+t*np.asarray(b,float) if not np.isscalar(a) else (1-t)*a+t*b
    except Exception:return b
def frames(n,cam=None,k=12):
    f,c0,_,_=TAB[n][:4];cam=cam or c0;out=[]
    s0,s1=S(),S();a0,_=f(s0,0);a1,hi=f(s1,1)
    for i in range(k):
        t=i/(k-1);t=t*t*(3-2*t)
        def g(s,e,t=t):
            s.p[:]=[lerp(p,q,t) for p,q in zip(s0.p,s1.p)];a=lerp(a0,a1,t);a['up']=nz(v(*a['up']));a['fwd']=nz(v(*a['fwd']))
            h0,h1,h=[np.asarray(x['hip'],float) for x in(a0,a1,a)];L_=dict(a['legs'])
            for q_ in L_:      # a foot that leaves the floor swings in an arc, the knee does not fold halfway
                p0,p1,p=[np.asarray(x['legs'][q_][0],float) for x in(a0,a1,a)]
                if np.linalg.norm(p1-p0)>.03:
                    w=p-h;d=(1-t)*np.linalg.norm(p0-h0)+t*np.linalg.norm(p1-h1);L_[q_]=(tuple(h+w*d/np.linalg.norm(w)),)+tuple(L_[q_][1:])
            a['legs']=L_;return a,hi
        m=f'{n}-f{i}';draw(m,g,cam,NOA,True);out.append(rgba(m))
    return out
if __name__=='__main__':
    n=sys.argv[1];k=int(sys.argv[2]) if len(sys.argv)>2 else 12;t0=time.time();F=frames(n,k=k);print('render s',round(time.time()-t0));os.makedirs('out/loop',exist_ok=True)
    for i,m in enumerate(F):m.save(f'out/loop/{n}_{i}.png')
