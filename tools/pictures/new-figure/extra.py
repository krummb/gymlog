"""Extra angles: name -> list of (what it is for, yaw, pitch, arrow or None = same arrow)."""
from angles import *
from ten import Dw
def low_solid(f):
    """low position solid, top as outline; same highlights"""
    def g(s,e):
        a,_=f(s,1-e);hi=f(S(),1)[1] if e else {};return a,hi
    return g
for n in('db_bench','incline_db_press'):TAB[n+'~']=(low_solid(TAB[n][0]),)+tuple(TAB[n][1:])
ud=lambda a,b,d=True:Dw(a,b,0,d)
EX=dict(trap_bar_deadlift=[('Back flat, chest up.',0,3,ud((.62,1.05,0),(.62,.63,0))),('Push the floor away, glutes and thighs.',-138,10,ud((0,1.05,1.0),(0,.63,1.0)))],
 goblet_squat=[('Knees in line with the toes.',0,8,ud((.62,1.15,0),(.62,.70,0))),('Sit between your hips.',-152,14,ud((-.62,1.15,0),(-.62,.70,0)))],
 db_sl_rdl=[('Hips level, both pointing at the floor.',-90,8,ud((0,.95,.62),(0,.55,.62),False))],
 copenhagen_long=[('Squeeze the top inner thigh. Hips up.',18,3,None)],
 hip_thrust=[('Stop at a straight line. Higher only bends the low back.',0,3,ud((0,.93,0),(0,1.14,0),False)),('Squeeze the glutes at the top.',20,-14,ud((0,.88,0),(0,1.12,0),False))],
 one_arm_row=[('Elbow to the back pocket. Feel it under the armpit.',-50,38,None)],straight_arm_pulldown=[('Shoulders down, pull with the lats.',-58,10,None)],
 db_bulgarian=[('Knee over the toes, not inwards.',90,5,ud((0,1.05,-.62),(0,.65,-.62)))],skater_bound=[('Land soft, knee over the toes. Hold 2 s.',4,6,None)],
 pallof_press=[("Both hands, straight out from the chest. Don't turn.",4,45,Dw((-.34,1.3,.22),(-.34,1.3,.62),0,True))],ball_leg_curl=[('Pull with the back of the thighs, hips up.',20,-14,None)],
 db_bench=[('Elbows halfway out, not straight to the sides.',-90,86,NOA)],incline_db_press=[('Elbows halfway out, not straight to the sides.',-90,60,NOA)],
 dead_bug=[('Low back pressed down. Stop before it lifts.',0,2,lambda c,n:Aw(c,(.74,.70,-.1),(.86,.44,-.1),8)+Aw(c,(-.76,.84,.17),(-1.06,.54,.17),-16))])
LOW={'db_bench','incline_db_press'}
def make(n,i,yaw,pit,ar,mar=1.07):
    m=f'{n}-{i}';src=n+'~' if n in LOW else n;cam=fit(src,yaw,pit,mar=mar);f,_,ar0,h=TAB[src][:4]
    for st in(studio.FRONT,studio.FRONTB):
        if n in st:st.add(m)
    draw(m,f,cam,ar or ar0,bool(h));rgba(m).save(f'out/N_{m}.png');print(m,cam,flush=True)
if __name__=='__main__':
    for n in sys.argv[1:] or list(EX):
        for i,(w,y,p,ar) in enumerate(EX[n],2):make(n,i,y,p,ar)
