import sys,body2;sys.modules['body']=body2
from batch5 import *
def turn():
    out=[]
    for i,y in enumerate((0,40,90,180)):
        s=S();person(s,v(0,.945,0),v(0,1,0),v(0,0,1),{'R':((-.11,.085,0),(0,0,1),(-.15,0,1)),'L':((.11,.085,0),(0,0,1),(.15,0,1))},{'R':((-.27,.89,.05),(-.4,0,-1),(-.05,-1,.1),(1,0,0),.2),'L':((.27,.89,.05),(.4,0,-1),(.05,-1,.1),(-1,0,0),.2)})
        b=render(s,'T%d'%i,(0,.93,0,.98,y,3),520);out.append(b)
    return out
def shade(b):
    M=b[...,0]==1;nn=np.clip(b[...,3],0,1);L=nz(v(-.5,.95,.7));t=.27+.62*(1-nn)**1.8+.24*np.clip(b[...,1:4]@L,0,1);o=np.ones((520,520,3))*hx('#1A1D22');o[M]=np.clip(hx('#59CCFF')*t[...,None],0,1)[M];return im8(o)
if __name__=='__main__':
    NR[0]=520;W_=Image.new('RGB',(2080,1040),'#14161A')
    for i,b in enumerate(turn()):W_.paste(shade(b),(i*520,0))
    for i,n in enumerate(('goblet_squat','db_sl_rdl','side_plank','reverse_fly')):
        rend(n);a=rgba(n,'alpha');a.save(f'out/H1_{n}.png');a=a.resize((516,516));W_.paste(Image.new('RGB',(516,516),'#1A1D22'),(i*520,522));W_.paste(a,(i*520,522),a)
    W_.save('t2.png')
