from PIL import Image
import sys,os,io
n=sys.argv[1];k=12;F=[Image.open(f'out/loop/{n}_{i}.png').convert('RGBA') for i in range(k)]
seq=list(range(k))+list(range(k-2,0,-1));dur=[80]*len(seq);dur[0]=600;dur[k-1]=700
print('frames',len(seq),'seconds',sum(dur)/1000)
for z in(500,400):
    R=[m.resize((z,z),Image.LANCZOS) for m in F];A=[R[i] for i in seq]
    for q in(80,60):
        p=f'out/loop/{n}_{z}_{q}.webp';A[0].save(p,save_all=True,append_images=A[1:],duration=dur,loop=0,quality=q,method=4,allow_mixed=False);print('animated webp',z,'q',q,os.path.getsize(p)//1000,'kB')
    G=[]
    for m in A:
        bg=Image.new('RGBA',m.size,(26,29,34,255));bg.alpha_composite(m);G.append(bg.convert('RGB').quantize(255))
    p=f'out/loop/{n}_{z}.gif';G[0].save(p,save_all=True,append_images=G[1:],duration=dur,loop=0,optimize=False);print('gif',z,os.path.getsize(p)//1000,'kB')
