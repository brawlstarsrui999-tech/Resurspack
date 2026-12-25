"""Generate the Soul Eater item rig. Coordinates in eighths of a block."""
from PIL import Image, ImageDraw
import random,json,io,zipfile,hashlib,os
from pathlib import Path
pack=Path(__file__).resolve().parents[1]/'TwixRPG-Full.zip'
assets={}
rng=random.Random(901)
def add(name,data):
    assets['assets/souleater/'+name]=data if isinstance(data,bytes) else json.dumps(data,separators=(',',':')).encode()
for rage in (False,True):
    img=Image.new('RGB',(128,128))
    draw=ImageDraw.Draw(img)
    for i,base in enumerate([(21,17,34),(44,37,65),(13,9,22),(65,49,86),(122,45,225),(215,153,255),(242,223,255),(94,71,127),(23,17,36),(36,27,53),(37,32,55),(26,19,43),(50,43,69),(31,25,48),(20,16,31),(43,32,60)]):
        X=i%4*32; Y=i//4*32
        for y in range(32):
            for x in range(32):
                d=min(x,y,31-x,31-y)
                n=rng.randrange(-5,6)+[9,0,-8,2][(x//5+y//7)%4]+(18 if y<3 else 0)
                if d<2:n+=-17 if x>28 or y>28 else 20
                if 4<=i<=6:
                    n+= (35 if rage else 0)+18-min(abs(16-x)+abs(16-y),26)
                img.putpixel((X+x,Y+y),tuple(max(0,min(255,v+n)) for v in base))
        if i>=8:
            p=[(X+16,Y)]
            for y in range(4,33,4): p.append((X+rng.randint(6,25),Y+min(31,y)))
            for line in [p,[p[3],(X+25,Y+9),(X+31,Y+3)],[p[5],(X+7,Y+26),(X,Y+25)]]:
                for w,c in [(6,'#451970'),(4,'#941cff'),(2,'#faadff')] if rage else [(4,'#32144d'),(2,'#7320cc'),(1,'#b05aff')]:
                    draw.line(line,c,w)
    b=io.BytesIO();img.save(b,'PNG')
    add('textures/item/'+('flare' if rage else 'abyss')+'.png',b.getvalue())
def box(x,y,z,w,h,d,t=0,angle=0,axis='z'):
    a=[x+8,y+8,z+8]; size=[w,h,d]
    u=t%4*4;v=t//4*4
    e={'from':[c-s/2 for c,s in zip(a,size)],'to':[c+s/2 for c,s in zip(a,size)],
       'faces':{f:{'uv':[u,v,u+4,v+4],'texture':'#skin'} for f in ['north','south','east','west','up','down']}}
    assert min(e['from'])>=-16 and max(e['to'])<=32
    if angle:e['rotation']={'origin':a,'axis':axis,'angle':angle}
    if t in (4,5,6):e.update(light_emission=15,shade=False)
    parts.append(e)
def save(name):
    for suffix,tex in [('', 'abyss'),('_rage','flare')]:
        key='souleater:item/'+name+suffix
        add('models/item/'+name+suffix+'.json',{'textures':{'skin':'souleater:item/'+tex,'particle':'#skin'},'elements':parts})
        add('items/'+name+suffix+'.json',{'model':{'type':'minecraft:model','model':key}})
    parts.clear()
parts=[]
box(0,0,0,13,16,8,8)
box(0,4,0,18,8,10,9)
box(0,-7,0,14,4,9,1)
for s in (-1,1):
    for j in range(4):
        box(s*(6-j*.62),5-j*3,4.4,7,2.6,3,10+j,22.5*s)
        box(s*(6-j*.65),4-j*3,5.6,6,.45,1,4,22.5*s)
        box(s*5,6-j*3,-4.2,7,2,2,1,-22.5*s)
    box(s*6,-8,0,4,6,8,12,22.5*s)
for j in range(6):box(0,7-j*2.6,-5.2,3,2,3,3,22.5,'x')
box(0,2,5.7,7,7,2,2,45)
box(0,2,6.6,6,6,1,3,45)
save('body')
for i,t in enumerate([4,5,6]):box(0,0,i*.56,5-i*1.55,5-i*1.55,1,t,45)
save('heart')
box(0,0,0,10,8,8,8)
box(0,-1,3,8,6,4,2)
box(0,-3,3,7,3,5,0)
for s in (-1,1):
    box(s*2.25,.4,5,3.6,1.1,1,4,22.5*s)
    box(s*2,.5,5.5,2.45,.65,.5,6,22.5*s)
    box(s*3,2,4.6,6,2.1,2.5,11,22.5*s)
    box(s*4.6,-1.5,3.7,2,6,3,1,-22.5*s)
    for j in range(3):box(s*(.6+j*1.1),-2.7,5.6,.58,1+j*.72,1,7)
    for j,(x,y,w,h,r) in enumerate([(5,3,3,5,-45),(7,5.5,2.5,5,-22.5),(7.7,8,1.7,3,0),(7.3,10,1,2.5,22.5)]):
        box(s*x,y,-1,w,h,w+1, [1,12,3,7][j],r*s)
box(0,2,5.1,2.4,2.4,2,3,45)
box(0,2,6,1.35,1.35,1,5,45)
save('head')
for s,name in [(-1,'a'),(1,'b')]:
    box(0,-4,0,5,10,6,0)
    box(s,0,0,8,6,9,9,-22.5*s)
    for j in range(3):
        box(s*(2+j),1-j*2,0,6,2,10,12+j,-22.5*s)
        box(s*(3+j*1.8),3-j*1.65,0,2.1,6-j,3,3,-45*s)
    save('arm'+name)
    box(0,-4,0,6,9,7,10)
    for j in range(3):box(s,-2-j*2.4,0,7-j*.7,2.1,8-j*.4,13-j,22.5*s)
    for j in range(4):
        x=(j-1.5)*1.5
        box(x,-9,1,1.35,4,2.5,1,22.5,'x')
        box(x,-12+j%2*.55,2,1.1,4,1.6,7,-45,'x')
        box(x,-13+j%2*.55,3.7,.75,1,2,5)
    box(-s*3,-8,3,2,5,2,3,-22.5*s)
    save('hand'+name)
    box(0,-6,0,5.8,12,6,0)
    box(0,-11,1,7,4,9,1)
    for j in range(3):
        box(0,-3-j*2.8,2.3,6.4,3,4,9+j)
        box((j-1)*2,-12,5.3,1.6,2,3,7)
    save('leg'+name)
box(0,0,0,5,5,5,4,45)
box(0,0,2,3,3,2,6,45)
for s in (-1,1):box(s*3,1,0,1,6,2,5,-22.5*s)
box(0,-4,0,2,4,2,5)
save('soul')
with zipfile.ZipFile(pack) as old:
    keep={n:old.read(n) for n in old.namelist() if not n.startswith('assets/souleater/')}
tmp=pack.with_suffix('.new')
with zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as z:
    for n,b in (keep|assets).items():
        info=zipfile.ZipInfo(n)
        z.writestr(info,b,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(tmp) as z:
    assert all(z.read(n)==b for n,b in keep.items())
os.replace(tmp,pack)
print(len(keep),'unchanged, added',len(assets),hashlib.sha1(pack.read_bytes()).hexdigest())
