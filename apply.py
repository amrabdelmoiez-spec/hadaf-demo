# Copies the picked openly licensed photos and clips into the app and writes the credits file.
import json, os, shutil, subprocess
P=json.load(open('picks.json'))
idx={i['file']:i for i in json.load(open('photos/index.json'))} if os.path.exists('photos/index.json') else {}
vdx={i['file']:i for i in json.load(open('clips/index.json'))} if os.path.exists('clips/index.json') else {}
www='app/www'; lines=['Openly licensed media used in this demo prototype','']
for dst,src in P.items():
    out=os.path.join(www,dst); os.makedirs(os.path.dirname(out),exist_ok=True)
    if src.endswith('.mp4'):
        shutil.copy(src,out); m=vdx.get(src,{})
        lines.append(f"{dst}: {m.get('title')} by {m.get('artist')} ({m.get('license')}) {m.get('src')}")
    else:
        from PIL import Image as _I; _im=_I.open(src).convert('RGB'); _im.thumbnail((900,900)); _im.save(out,quality=80); m=idx.get(src,{})
        lines.append(f"{dst}: {m.get('title')} by {m.get('creator')} ({m.get('license')} {m.get('license_version') or ''}) {m.get('src')}")
    print(dst,'<-',src)
os.makedirs(www+'/vid',exist_ok=True); open(www+'/vid/CREDITS.txt','w').write('\n'.join(lines)+'\n')
# review sheet of what was picked, committed back so it can be checked
try:
    from PIL import Image, ImageDraw
    items=list(P.items()); cols=6; rows=(len(items)+cols-1)//cols
    sh=Image.new('RGB',(cols*220,rows*200),'white'); d=ImageDraw.Draw(sh)
    for k,(dst,src) in enumerate(items):
        f=src.replace('.mp4','.jpg'); im=Image.open(f).convert('RGB'); im.thumbnail((220,170))
        x=(k%cols)*220; y=(k//cols)*200; sh.paste(im,(x,y)); d.text((x+2,y+180),dst,fill='black')
    sh.save('picks-sheet.jpg',quality=75); print('sheet ok')
except Exception as e: print('sheet err',e)
