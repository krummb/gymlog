from test2 import *
NR[0]=1040;N_=('reverse_fly','goblet_squat','db_sl_rdl','side_plank')
for n in N_:rend(n);rgba(n,'alpha').save(f'out/H1_{n}.png')
F=lambda s,b='-Bold':ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{b}.ttf',s)
c=Image.new('RGB',(1080,2420),'#14161A');d=ImageDraw.Draw(c);d.text((200,16),'Now',font=F(40),fill='#fff');d.text((680,16),'New test',font=F(40),fill='#fff')
for i,n in enumerate(N_):
    for j,p in enumerate(('C1','H1')):
        x,y=8+j*536,80+i*536;d.rectangle((x,y,x+528,y+528),fill='#1A1D22');a=Image.open(f'out/{p}_{n}.png').resize((528,528),Image.LANCZOS);c.paste(a,(x,y),a)
        a=a.resize((120,120),Image.LANCZOS);X=8+j*536+i*132;d.rectangle((X,2236,X+124,2360),fill='#1A1D22');c.paste(a,(X+2,2238),a)
d.text((10,2372),'Bottom row: size on the Today screen',font=F(24,''),fill='#D5D8DD');c.save('pilot/New figure test.png')
T_=Image.new('RGB',(1560,620),'#1A1D22')
for i,b in enumerate(turn()[1:]):T_.paste(shade(b).resize((560,560)).crop((20,0,540,560)),(i*520,30))
T_.save('pilot/New figure turnaround.png')
