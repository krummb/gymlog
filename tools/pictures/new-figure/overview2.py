"""Labelled sheets of the paused gym program's 30 pictures."""
import cv2,numpy as np
from ne import NE
ALL=sorted(NE)
if __name__=='__main__':
    z,c,g=400,4,34;print(len(ALL))
    for p in range(0,len(ALL),16):
        ns=ALL[p:p+16];r=-(-len(ns)//c);S=np.full((r*(z+g),c*z,3),(34,29,26),np.uint8)
        for i,n in enumerate(ns):
            m=cv2.resize(cv2.imread(f'out/N_{n}.png',-1),(z,z),interpolation=cv2.INTER_AREA);a=m[:,:,3:]/255.;y,x=(i//c)*(z+g),(i%c)*z
            S[y+g:y+g+z,x:x+z]=(S[y+g:y+g+z,x:x+z]*(1-a)+m[:,:,:3]*a).astype(np.uint8);cv2.putText(S,n,(x+10,y+24),0,.62,(230,220,205),1,cv2.LINE_AA)
        cv2.imwrite(f'send/Gym-program-{p//16+1}.png',S)
