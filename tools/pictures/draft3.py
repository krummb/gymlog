from test2 import *
NR[0]=520;N_=('reverse_fly','pull_up','db_shoulder_press','db_bench','wrist_curl','goblet_squat','side_plank','deadlift')
c=Image.new('RGB',(1080,2570),'#14161A');d=ImageDraw.Draw(c);F=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)

import body2_v1,test2
def row(y,t):
    d.text((14,y+10),t,font=F(32),fill='#fff')
    for i,b in enumerate(turn()):
        a=shade(b).crop((140,20,380,510)).resize((270,551),Image.LANCZOS);c.paste(a,(i*270,y+60))
new=test2.person;test2.person=body2_v1.person;globals()['turn'].__globals__['person']=body2_v1.person;row(0,'Previous test');turn.__globals__['person']=new;row(620,'New draft: smooth arms, no face, a bit stronger')
for i,n in enumerate(N_[:6]):
    rend(n);a=rgba(n,'alpha').resize((356,356),Image.LANCZOS)
    x,y=i%2*540,1250+i//2*0
    X,Y=i%3*360,1250+i//3*360;c.paste(Image.new('RGB',(356,356),'#1A1D22'),(X,Y));c.paste(a,(X,Y),a)
for i,n in enumerate(N_[6:]):
    rend(n);a=rgba(n,'alpha').resize((536,536),Image.LANCZOS);X,Y=i*540,1972;c.paste(Image.new('RGB',(536,536),'#1A1D22'),(X,Y));c.paste(a,(X,Y),a)
d.text((14,2526),'Low-resolution draft',font=F(24),fill='#9AA1AC');c.save('pilot/New figure draft 2.png')
