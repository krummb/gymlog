// z-buffer: verts(n*8: x y z nx ny nz w1 w2) + mat per vertex, tris -> same 12-float buffer as rm.c
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef float f;
int main(int c,char**s){int n=atoi(s[3]);f C[3]={atof(s[4]),atof(s[5]),atof(s[6])},H=atof(s[7]),yw=atof(s[8])*M_PI/180,pt=atof(s[9])*M_PI/180;
 f bk[3]={sinf(yw)*cosf(pt),sinf(pt),cosf(yw)*cosf(pt)},R[3]={cosf(yw),0,-sinf(yw)},U[3]={bk[1]*R[2]-bk[2]*R[1],bk[2]*R[0]-bk[0]*R[2],bk[0]*R[1]-bk[1]*R[0]};
 FILE*F=fopen(s[1],"rb");int nv,nt;if(!fread(&nv,4,1,F)||!fread(&nt,4,1,F))return 1;f*V=malloc(nv*36);int*T=malloc(nt*12);if(!fread(V,36,nv,F)||!fread(T,12,nt,F))return 1;fclose(F);
 f*O=calloc((size_t)n*n*12,4);for(long i=0;i<(long)n*n;i++)O[i*12+4]=9e9;
 f*P=malloc(nv*12);
 #define D(a,b) (a[0]*b[0]+a[1]*b[1]+a[2]*b[2])
 for(int i=0;i<nv;i++){f*v=V+i*9,d[3]={v[0]-C[0],v[1]-C[1],v[2]-C[2]};P[i*3]=(D(d,R)/H+1)*n/2;P[i*3+1]=(1-D(d,U)/H)*n/2;P[i*3+2]=3-D(d,bk);}
 for(int t=0;t<nt;t++){int*q=T+t*3;f*a=P+q[0]*3,*b=P+q[1]*3,*e=P+q[2]*3;f A=(b[0]-a[0])*(e[1]-a[1])-(b[1]-a[1])*(e[0]-a[0]);if(fabsf(A)<1e-9)continue;
  int x0=fmaxf(0,floorf(fminf(a[0],fminf(b[0],e[0])))),x1=fminf(n-1,ceilf(fmaxf(a[0],fmaxf(b[0],e[0])))),y0=fmaxf(0,floorf(fminf(a[1],fminf(b[1],e[1])))),y1=fminf(n-1,ceilf(fmaxf(a[1],fmaxf(b[1],e[1]))));
  for(int y=y0;y<=y1;y++)for(int x=x0;x<=x1;x++){f px=x+.5f,py=y+.5f;f w2=((b[0]-a[0])*(py-a[1])-(b[1]-a[1])*(px-a[0]))/A,w1=((px-a[0])*(e[1]-a[1])-(py-a[1])*(e[0]-a[0]))/A,w0=1-w1-w2;
   if(w0<-1e-4||w1<-1e-4||w2<-1e-4)continue;f z=w0*a[2]+w1*b[2]+w2*e[2];f*o=O+((long)y*n+x)*12;if(z>=o[4])continue;
   f m[9];for(int k=0;k<9;k++)m[k]=w0*V[q[0]*9+k]+w1*V[q[1]*9+k]+w2*V[q[2]*9+k];f l=sqrtf(m[3]*m[3]+m[4]*m[4]+m[5]*m[5])+1e-9;f N[3]={m[3]/l,m[4]/l,m[5]/l};
   f nz=D(N,bk);o[0]=1;o[1]=D(N,R);o[2]=D(N,U);o[3]=nz;o[4]=z;o[5]=1;o[6]=1;o[7]=m[6];o[8]=m[7];o[9]=m[8];o[10]=m[1];}}
 for(int y=0;y<n;y++)for(int x=0;x<n;x++){f*o=O+((long)y*n+x)*12;if(o[0]==0){o[4]=0;}}
 F=fopen(s[2],"wb");fwrite(O,4,(size_t)n*n*12,F);return 0;}
