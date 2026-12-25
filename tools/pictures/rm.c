#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
// prim: type,mat,k,w1,w2, a3,b3,c3 , r1,r2,r3 , ax3, ay3  => 23 floats
#define NP 23
typedef float f; typedef struct{f x,y,z;}V;
static f*P;static int N;
static inline V v(f x,f y,f z){V a={x,y,z};return a;}
static inline V add(V a,V b){return v(a.x+b.x,a.y+b.y,a.z+b.z);} static inline V sub(V a,V b){return v(a.x-b.x,a.y-b.y,a.z-b.z);}
static inline V mul(V a,f s){return v(a.x*s,a.y*s,a.z*s);} static inline f dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static inline f len(V a){return sqrtf(dot(a,a));} static inline V nrm(V a){return mul(a,1/len(a));}
static inline V cr(V a,V b){return v(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static inline f cl(f x,f a,f b){return x<a?a:x>b?b:x;}
static f prim(const f*q,V p){
  V a=v(q[5],q[6],q[7]);int t=q[0];
  if(t==0){V b=v(q[8],q[9],q[10]);V ba=sub(b,a),pa=sub(p,a);f h=cl(dot(pa,ba)/(dot(ba,ba)+1e-9f),0,1);return len(sub(pa,mul(ba,h)))-(q[14]+(q[15]-q[14])*h);}
  V X=v(q[17],q[18],q[19]),Y=v(q[20],q[21],q[22]),Z=cr(X,Y);V d=sub(p,a);V l=v(dot(d,X),dot(d,Y),dot(d,Z));
  if(t==1){V u=v(l.x/q[14],l.y/q[15],l.z/q[16]),w=v(u.x/q[14],u.y/q[15],u.z/q[16]);f k0=len(u),k1=len(w);return k1<1e-6f?-q[14]:k0*(k0-1)/k1;}
  if(t==3){f x=fabsf(l.x)-q[14]+.008f,y=sqrtf(l.y*l.y+l.z*l.z)-q[15]+.008f;return sqrtf(fmaxf(x,0)*fmaxf(x,0)+fmaxf(y,0)*fmaxf(y,0))+fminf(fmaxf(x,y),0)-.008f;}
  f r=q[8];V e=v(fabsf(l.x)-q[14]+r,fabsf(l.y)-q[15]+r,fabsf(l.z)-q[16]+r);
  V m=v(fmaxf(e.x,0),fmaxf(e.y,0),fmaxf(e.z,0));return len(m)+fminf(fmaxf(e.x,fmaxf(e.y,e.z)),0)-r;}
static f map(V p,int*mat){
  f d=1e3,o=1e3;int om=2;
  for(int i=0;i<N;i++){const f*q=P+i*NP;f e=prim(q,p);
    if(q[1]>1.5f){if(e<o){o=e;om=q[1];}}
    else{f k=q[2]*4,h=fmaxf(k-fabsf(d-e),0)/k;d=fminf(d,e)-h*h*k*.25f;}}
  if(mat)*mat=o<d?om:1;return fminf(o,d);}
static void wts(V p,f*a,f*b){f d=map(p,0);*a=*b=0;for(int i=0;i<N;i++){const f*q=P+i*NP;if(q[1]<1.5f&&(q[3]>0||q[4]>0)){f e=prim(q,p)-d;f t=1-cl((e-.012f)/.005f,0,1);t=t*t*(3-2*t);*a=fmaxf(*a,t*q[3]);*b=fmaxf(*b,t*q[4]);}}}
int main(int c,char**s){ // prims out n cx cy cz half yaw pitch
  FILE*F=fopen(s[1],"rb");fseek(F,0,2);N=ftell(F)/4/NP;rewind(F);P=malloc(N*NP*4);if(!fread(P,4,N*NP,F))return 1;fclose(F);
  int n=atoi(s[3]);V C=v(atof(s[4]),atof(s[5]),atof(s[6]));f H=atof(s[7]),yw=atof(s[8])*M_PI/180,pt=atof(s[9])*M_PI/180;
  V bk=v(sinf(yw)*cosf(pt),sinf(pt),cosf(yw)*cosf(pt)),R=nrm(cr(v(0,1,0),bk)),U=cr(bk,R);
  V L=nrm(add(add(mul(R,-.5f),mul(U,.95f)),mul(bk,.7f)));
  f*O=calloc(n*n*12,4);
  #pragma omp parallel for schedule(dynamic,8)
  for(int j=0;j<n;j++)for(int i=0;i<n;i++){f*o=O+(j*n+i)*12;
    V ro=add(add(add(C,mul(R,(2*(i+.5f)/n-1)*H)),mul(U,(1-2*(j+.5f)/n)*H)),mul(bk,3)),rd=mul(bk,-1);f t=0;int hit=0,m=0;
    f tf=rd.y<-1e-3f?-ro.y/rd.y:1e9;f mx=fminf(6,tf);
    for(int k=0;k<160&&t<mx;k++){f d=map(add(ro,mul(rd,t)),0);if(d<.0007f){hit=1;break;}t+=d*.85f;}
    V p,nn;if(hit){p=add(ro,mul(rd,t));map(p,&m);f e=.0012f;
      nn=nrm(v(map(v(p.x+e,p.y,p.z),0)-map(v(p.x-e,p.y,p.z),0),map(v(p.x,p.y+e,p.z),0)-map(v(p.x,p.y-e,p.z),0),map(v(p.x,p.y,p.z+e),0)-map(v(p.x,p.y,p.z-e),0)));
      if(m==1)wts(p,o+7,o+8);}
    else if(tf<8){t=tf;p=add(ro,mul(rd,t));p.y=0;nn=v(0,1,0);m=9;}else continue;
    f ao=0,sc=1;for(int k=1;k<=6;k++){f h=.012f+.03f*k*(m==9?1.3f:1);f d=fminf(map(add(p,mul(nn,h)),0),m==9?9:p.y+nn.y*h+.0f);ao+=(h-d)*sc;sc*=.72f;}
    ao=cl(1-ao*4.2f,0,1);
    f sh=1,q=.02f;for(int k=0;k<40&&q<2;k++){f d=map(add(add(p,mul(nn,.004f)),mul(L,q)),0);sh=fminf(sh,9*d/q);if(sh<0.005f)break;q+=cl(d,.012f,.12f);}
    o[0]=m;o[1]=dot(nn,R);o[2]=dot(nn,U);o[3]=dot(nn,bk);o[4]=t;o[5]=ao;o[6]=cl(sh,0,1);o[9]=p.x;o[10]=p.y;o[11]=p.z;}
  F=fopen(s[2],"wb");fwrite(O,4,n*n*12,F);fclose(F);return 0;}
