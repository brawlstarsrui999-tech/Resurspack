"""Build only the Eclipse Sentinel models in the existing TwixRPG archive."""
from pathlib import Path
from PIL import Image, ImageDraw
from math import sin,cos,pi
import zipfile,io,random,json,hashlib
pack=Path(__file__).resolve().parents[1]/'TwixRPG-Full.zip'
rng=random.Random(707)
palette=[(228,228,239),(179,176,202),(246,244,238),(116,109,146),
         (34,22,55),(18,12,32),(88,40,150),(168,81,251),
         (244,176,52),(255,226,109),(160,88,31),(255,246,188),
         (108,242,255),(56,34,90),(234,211,255),(67,67,104)]
img=Image.new('RGB',(128,128))
draw=ImageDraw.Draw(img)
for i,color in enumerate(palette):
    X,Y=i%4*32,i//4*32
    for x in range(32):
        for y in range(32):
            k=min(x,y,31-x,31-y)
            n=rng.randint(-6,6)+[0,8,-6,4][(x//6+y//4)%4]+12-y*.7
            if k<2:n+=16 if min(x,y)<2 else -27
            if 8<=i<12 and (x+y)%19<4:n+=27
            img.putpixel((X+x,Y+y),tuple(int(max(0,min(255,v+n))) for v in color))
    if i in [4,6,13,15]:
        for r in (13,10,4):
            draw.line([(X+16,Y+16-r),(X+16+r,Y+16),(X+16,Y+16+r),(X+16-r,Y+16),(X+16,Y+16-r)],'#9755e3' if i!=15 else '#e2af5c',1)
    if i in [0,1,3]:
        for j in range(6):
            x=X+rng.randint(3,22);y=Y+rng.randint(4,25)
            draw.line((x,y,x+4,y-3),tuple(c-22 for c in color))
b=io.BytesIO();img.save(b,'PNG')
assets={'textures/item/ivory.png':b.getvalue()}
parts=[]
def box(x,y,z,w,h,d,t,angle=0,axis='z'):
    c=[8+x,8+y,8+z];s=[w,h,d];u=t%4*4;v=t//4*4
    e={'from':[a-l/2 for a,l in zip(c,s)],'to':[a+l/2 for a,l in zip(c,s)],
       'faces':{f:{'texture':'#skin','uv':[u,v,u+4,v+4]} for f in 'north south east west up down'.split()}}
    assert min(e['from'])>=-16 and max(e['to'])<=32
    if angle:e['rotation']={'origin':c,'axis':axis,'angle':angle}
    if t in (7,11,12,14):e.update(light_emission=15,shade=False)
    parts.append(e)
def save(name):
    model={'textures':{'skin':'twixeclipse:item/ivory','particle':'#skin'},'elements':parts}
    assets['models/item/'+name+'.json']=json.dumps(model,separators=(',',':')).encode()
    assets['items/'+name+'.json']=json.dumps({'model':{'type':'minecraft:model','model':'twixeclipse:item/'+name}}).encode()
    parts.clear()
# Cuirass, lamellar waist, split solar insignia
box(0,0,0,13,16,7,5)
box(0,5,0,17,6,8,1)
for s in [-1,1]:
    box(4.4*s,4,3,8.4,5.4,5,0,22.5*s)
    box(5*s,6,4.8,8,1,2,8,22.5*s)
    for j in range(3):
        box(s*(3.6-j*.3),.1-2.35*j,3.5,6,2.2,2,[2,0,1][j],22.5*s)
    box(s*6,-7,0,4,7,8,4,22.5*s)
    box(s*6,-8.5,0,4.3,.7,8.4,8,22.5*s)
box(0,-6,0,14,2,9,15)
box(0,-7,5,3,3,1,8,45)
for i,t in enumerate([10,9,5,7,12]):box(0,3,5.3+i*.37,5-i*.92,5-i*.92,.7,t,45)
save('body')
# Faceless helmet, forked crown and vertical glacial lens
box(0,0,0,9,8,8,5)
box(0,2,-1,10,5,7,1)
for s in [-1,1]:
    box(s*3.8,.3,2,2.5,8,5,0,-22.5*s)
    box(s*2.8,2,4.2,5,1.1,2,8,22.5*s)
    box(s*4.2,3,-1,1.7,7,2,9,-22.5*s)
    box(s*2,-2,4,2,4,2,4,-22.5*s)
    box(s*1.8,0,4.5,3.4,.55,1,12,22.5*s)
box(0,.6,5,1.7,7,1,15)
box(0,.6,5.6,.67,5,1,12)
box(0,3.5,5.7,1.3,1.3,1,11,45)
save('head')
for s,k in [(-1,'a'),(1,'b')]:
    box(0,-4,0,5,9,6,1)
    for j in range(3):
        box(s*(1+j*.55),1-j*1.6,0,8-j*.6,2,9-j*.4,[2,0,8][j],-22.5*s)
    box(s*4,1,0,1.7,3.8,4,15,22.5*s)
    box(s*5,1,0,.6,2.2,2.2,7,45,'x')
    save('arm'+k)
    box(0,-4,0,5,8,6,4)
    for j in range(3):box(0,-2-2*j,1,6-.3*j,2,6,[0,1,15][j],22.5*s)
    box(0,-7,0,5.5,1,6,8)
    for j in range(4):box((j-1.5)*1.22,-9,0,1,3.5,4,3)
    if s==1:
        box(3,-6,0,2,9,4,10)
        box(3,-9,1,3,2,9,8)
        box(3,-10,1,2,1.4,6,7)
        for j in range(4):
            box(3,-11.5-j*3.2,1+j*.5,1.3,3.4,5-j*.92,2)
            box(3,-11.5-j*3.2,3.5+j*.04,1.5,3.4,.64,12)
            box(3.75,-11.5-j*3.2,.8+j*.45,.3,3.4,.7,7)
    save('hand'+k)
    box(0,-5,0,5.8,10,6,5)
    box(0,-3,1,6,6,6,0)
    box(0,-8,0,6,6,6,1)
    box(0,-6,3,4.3,4.3,2,8,45)
    box(0,-6,4,3,3,1,4,45)
    box(0,-11,1,6.5,4,9,15)
    box(0,-10,4,6.6,1,4,9)
    box(0,-12,5,6,2,3,0)
    save('leg'+k)
for x in range(-3,4):
    h=17+abs(x)
    box(x*2,-h/2,0,2,h,1,6 if abs(x)==3 else 4)
    box(x*2,1-h,-.2,2,1,1.2,8)
save('cloak')
# Segmented floating golden astrolabe, independently rotating around Y
for i in range(16):
    a=2*pi*i/16
    x,z=8.8*sin(a),8.8*cos(a)
    angle=((i+2)%4-2)*22.5
    w,d=(3.2,1.4) if ((i+2)//4)%2==0 else (1.4,3.2)
    box(x,0,z,w,1.2,d,8,angle,'y')
    box(x,.65,z,w,.3,d,11,angle,'y')
    if i%2==0:
        box(x,-.5,z,2,2.5 if i%4 else 4,2,10,45,'y')
        box(x,-.45,z,2.2,1.1,2.2,7 if i%4 else 12,45,'y')
        box(x,1.4,z,1,1.5,1,9,45,'y')
save('halo')
prefix='assets/twixeclipse/'
with zipfile.ZipFile(pack) as old:
    keep={n:old.read(n) for n in old.namelist() if not n.startswith(prefix)}
tmp=pack.with_suffix('.new')
with zipfile.ZipFile(tmp,'w') as out:
    for n,data in (keep|{prefix+k:v for k,v in assets.items()}).items():
        out.writestr(zipfile.ZipInfo(n),data,compress_type=zipfile.ZIP_DEFLATED)
with zipfile.ZipFile(tmp) as z:
    assert z.testzip() is None and all(z.read(k)==v for k,v in keep.items())
tmp.replace(pack)
digest=hashlib.sha1(pack.read_bytes()).hexdigest()
pack.with_suffix('.zip.sha1').write_text(digest+'  '+pack.name+'\n')
print(len(keep),'preserved',len(assets),'added',digest)
