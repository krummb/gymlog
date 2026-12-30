from gl import *
for n in sys.argv[1:]:
    f,cam,ar,h=TAB[n][:4]
    draw(n,f,cam,ar,bool(h));rgba(n).resize((500,500),Image.LANCZOS).save(f'out/gl/still-{n}.png');print(n,flush=True)
