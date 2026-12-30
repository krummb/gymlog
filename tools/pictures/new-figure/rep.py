from gl import *
for n in('db_shoulder_press','face_pull','overhead_press','straight_arm_pulldown'):
    F=G[n][0]()
    for i in range(9):
        e=i/8;s=S();a,_=F(s,e);J=Jp(norm(dict(a)));k='R';d=nz(J['w'+k]-J['e'+k]);print(n,round(e,2),len(s.p),'fore',round(math.degrees(math.acos(min(1,abs(d[1]))))),'el-sh cm',round((J['e'+k]-J['s'+k])[1]*100,1),'elb',round(ang(J['s'+k],J['e'+k],J['w'+k])),'e',J['e'+k].round(2),'g',J['g'+k].round(2),'s',J['s'+k].round(2))
