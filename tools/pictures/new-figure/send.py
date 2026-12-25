from PIL import Image
N='out/N_%s.png';S='send/'
W=Image.new('RGB',(1800,900),'#1A1D22')
for i in range(4):t=Image.open(N%f'st{i}').crop((260,0,780,1040)).resize((450,900),Image.LANCZOS);W.paste(t,(i*450,0),t)
W.save(S+'New figure standing.png');ims=[W]
for n,f in(('deadlift','New figure deadlift'),('db_shoulder_press','New figure shoulder press')):
    t=Image.open(N%n).resize((1000,1000),Image.LANCZOS);c=Image.new('RGB',t.size,'#1A1D22');c.paste(t,(0,0),t);c.save(S+f+'.png');ims.append(c)
c=Image.new('RGB',(2000,1900));c.paste(ims[1],(0,0));c.paste(ims[2],(1000,0));c.paste(W,(100,1000));c.save('l3.png')
