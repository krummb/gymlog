"""MakeHuman body (CC0) shaped for the pictures: lean man, 1.84 m, no face."""
import numpy as np,gzip,json,scipy.sparse as sp,scipy.sparse.linalg as sl
D='/home/claude/mh/mpfb2/src/mpfb/data/'
V=[];G={};F=[];FG=[];cur=None
for l in open(D+'3dobjs/base.obj'):
    if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
    elif l[:2]=='g ':cur=l.split()[1]
    elif l[:2]=='f ':
        ix=[int(a.split('/')[0])-1 for a in l.split()[1:]];F.append(ix);FG.append(cur);G.setdefault(cur,set()).update(ix)
V=np.array(V);FG=np.array(FG)
def tgt(p):
    d=np.zeros_like(V)
    for l in gzip.open(D+'targets/'+p+'.target.gz','rt'):
        s=l.split()
        if len(s)==4 and s[0][0]!='#':d[int(s[0])]=[float(x) for x in s[1:]]
    return d
def shape(muscle=.62,weight=.36,extra={},female=0.):
    X=V.copy();m='macrodetails/'
    def lv(x,n):return {'min'+n:max(0,1-2*x),'average'+n:1-abs(2*x-1),'max'+n:max(0,2*x-1)}
    for sx,gs in(('male',1-female),('female',female)):
        if gs<=0:continue
        for r in('african','asian','caucasian'):X+=gs*tgt(f'{m}{r}-{sx}-young')/3
        for a,wa in lv(muscle,'muscle').items():
            for b,wb in lv(weight,'weight').items():
                w=wa*wb*gs
                if w>0:
                    X+=w*tgt(f'{m}universal-{sx}-young-{a}-{b}')
                    X+=w*.6*tgt(f'{m}proportions/{sx}-young-{a}-{b}-idealproportions')
                    X+=w*.35*tgt(f'{m}height/{sx}-young-{a}-{b}-maxheight')
                    if sx=='female':
                        try:X+=w*tgt(f'breast/female-young-{a}-{b}-mincup-averagefirmness')
                        except FileNotFoundError:print('no breast target',a,b)
    for k,w in extra.items():X+=w*tgt(k)
    return X
def cubes(X):return {g[6:]:X[sorted(i)].mean(0) for g,i in G.items() if g.startswith('joint-')}
if __name__=='__main__':
    X=shape();b=np.array(sorted(G['body']));c=cubes(X);h=X[b,1].max()-X[b,1].min();print(len(b),'height',h)
    s=1.84/h
    d=lambda a,b_:round(np.linalg.norm(c[a]-c[b_])*s,3)
    print('thigh',d('l-upper-leg','l-knee'),'shin',d('l-knee','l-ankle'),'uarm',d('l-shoulder','l-elbow'),'farm',d('l-elbow','l-hand'),'shw',d('l-shoulder','r-shoulder')/2,'hipw',d('l-upper-leg','r-upper-leg')/2,'torso',((c['l-shoulder']-c['l-upper-leg'])*s)[1].round(3))
    print(sorted(c))
