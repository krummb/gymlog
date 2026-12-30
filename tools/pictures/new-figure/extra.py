"""Extra angles: name -> list of (what it is for, yaw, pitch, arrow or None = same arrow)."""
from angles import *
from ten import Dw
EX=dict(trap_bar_deadlift=[('from behind: glutes and thighs',-138,10,Dw((0,1.05,1.0),(0,.63,1.0),0,True)),('from the side: flat back',0,3,Dw((.62,1.05,0),(.62,.63,0),0,True))],
 goblet_squat=[('from the front: knees out over toes',14,8,Dw((.62,1.15,0),(.62,.70,0),0,True)),('from behind: glutes, back',-152,14,Dw((-.62,1.15,0),(-.62,.70,0),0,True))],
 hip_thrust=[('from the feet: hips level',52,3,None),('from below: glutes',-30,-24,None)],
 db_sl_rdl=[('from behind: hips level, muscles',-78,6,lambda c,n:Aw(c,(0,.95,.62),(0,.55,.62)))],
 side_plank=[('from low down: side abs',0,-22,None)],
 copenhagen_long=[('from the front: inner thigh',18,3,None)])
def make(n,i,yaw,pit,ar,mar=1.07):
    m=f'{n}-{i}';cam=fit(n,yaw,pit,mar=mar);f,_,ar0,h=TAB[n][:4]
    for st in(studio.FRONT,studio.FRONTB):
        if n in st:st.add(m)
    draw(m,f,cam,ar or ar0,bool(h));rgba(m).save(f'out/N_{m}.png');print(m,cam,flush=True)
if __name__=='__main__':
    for n in sys.argv[1:] or list(EX):
        for i,(w,y,p,ar) in enumerate(EX[n],2):make(n,i,y,p,ar)
