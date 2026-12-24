import sys
from colours import *
def sheet(ns,out,cols=3,s=520):
    F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',22);r=-(-len(ns)//cols);c=Image.new('RGB',(cols*s,r*(s+34)),'#14161A');d=ImageDraw.Draw(c)
    for i,n in enumerate(ns):
        x,y=i%cols*s,i//cols*(s+34);d.rectangle((x+3,y+3,x+s-3,y+s-3),fill='#1A1D22');a=Image.open(f'out/C1_{n}.png').resize((s-6,s-6),Image.LANCZOS);c.paste(a,(x+3,y+3),a);d.text((x+10,y+s+2),n,font=F,fill='#E6E6E6')
    c.save(out)
if __name__=='__main__':
    ns=sys.argv[1:] or list(P)
    for n in ns:rend(n);rgba(n,'alpha').save(f'out/C1_{n}.png')
    sheet(ns,'sheet.png')
