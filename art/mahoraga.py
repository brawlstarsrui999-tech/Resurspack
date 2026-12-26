"""Build a standalone Mahoraga namespace from the rig's local cuboids. 8 units = 1 block."""
import math,random,io,hashlib,json,zipfile,subprocess
from pathlib import Path
from PIL import Image,ImageDraw
from math import sin,cos,pi
pack=Path(__file__).resolve().parents[1]/'TwixRPG-Full.zip'
assets={}
def png(k,img):
    b=io.BytesIO();img.save(b,'PNG');assets['textures/item/'+k+'.png']=b.getvalue()
rng=random.Random(117)
# 32px material tiles: shaded skin, bone, ink, textiles, wrappings, brass and blade.
base=['e1e5e7','f2f4f4','bdc4ce','959eac','272734','13121c','343e40','243031','aeb0ba','d3d3d5','b39245','efcd72','80632f','fff0b2','e7f5fe','fffdf3']
tex=Image.new('RGB',(128,128))
draw=ImageDraw.Draw(tex)
for i,c in enumerate(base):
    X,Y=i%4*32,i//4*32
    rgb=bytes.fromhex(c)
    for y in range(32):
        for x in range(32):
            edge=min(x,31-x,y,31-y)
            n=rng.randint(-4,4)+round((14-y)/5)*3
            if i<=3:
                n+=5 if (x-12)**2+(y-10)**2<112 else -5
                n-=16 if x>27 or y>27 else 0
                if x in [1,2] and 4<y<22:n+=7
            if i in [6,7,8,9]:n+=[0,4,8,4,-3,-7,-9,-3][((x+(y//10))//2)%8]
            if i>=10:n+=[0,-12,8,20,-6,0][(x+y)//4%6]
            if edge==0:n-=9
            tex.putpixel((X+x,Y+y),tuple(max(0,min(255,b+n)) for b in rgb))
    if i<4:
        for x,y,k in [(3,25,1),(5,26,1),(23,6,-1),(21,5,-1)]:
            draw.line((X+x,Y+y,X+x+3,Y+y-3*k),tuple(b-33 for b in rgb))
    if i==4:draw.line((X+1,Y+2,X+29,Y+2),'#656074',2)
png('marble',tex);png('ink',Image.new('RGB',(128,128),(9,6,16)))
parts=[]
def box(x,y,z,w,h,d,t,angle=0,axis='z'):
    c=[8+x,8+y,8+z];s=[w,h,d];u=t%4*4;v=t//4*4
    e={'from':[a-l/2 for a,l in zip(c,s)],'to':[a+l/2 for a,l in zip(c,s)],
       'faces':{f:{'texture':'#skin','uv':[u,v,u+4,v+4]} for f in 'north south east west up down'.split()}}
    assert min(e['from'])>=-16 and max(e['to'])<=32
    if angle:e['rotation']={'origin':c,'axis':axis,'angle':angle}
    if t in (13,14,15):e.update(light_emission=15,shade=False)
    parts.append(e)
def put(k,d):assets[k+'.json']=json.dumps(d,separators=(',',':')).encode()
def save(name):
    for suffix,skin in [('','marble'),('_shadow','ink')]:
        if name in ['seal','pool'] and suffix:continue
        k=name+suffix
        put('models/item/'+k,{'textures':{'skin':'twixmaho:item/'+skin,'particle':'#skin'},'elements':parts})
        put('items/'+k,{'model':{'type':'minecraft:model','model':'twixmaho:item/'+k}})
    parts.clear()
# Back, trapezius, deltoid insertion and pecs. Dark rosary sits above the rib cage.
box(0,.5,0,10.2,12,5.7,2)
box(0,4,0,14,6,6.4,0)
box(0,8,.8,5.8,5,5,0)
for s in (-1,1):
    box(s*4.3,6,.3,7,4,5.8,0,-s*22.5)
    box(s*5.4,1,0,3.4,9,5.9,0,-s*22.5)
    box(s*3.9,4,2.45,7.5,5,3.4,0)
    box(s*3.9,4.6,4,6.5,3.3,1,1)
    box(s*4,4,-2.4,6.5,6,2.2,2,-s*22.5)
    box(s*4,7.9,1.9,1.6,5,2,2,s*22.5)
    for j in range(3):
        box(s*1.88,.65-1.89*j,2.92,3.55,1.85,1.25,0)
        box(s*(5.33-.48*j),.82-1.93*j,2.56,2.6,1.5,1.38,2,45*s)
    box(s*3.4,6.2,4.7,5.5,.31,.36,4,22.5*s)
    for j in range(2):
        x=s*(2+3*j);y=5.6+1.2*j
        box(x,y,4.94,.85,.88,.47,5,45);box(x,y,5.17,.45,.46,.24,3)
        box(x,y-.95,5,.35,1.25,.33,4)
box(0,5.18,4.95,4,.34,.4,4)
box(0,4.65,5.08,.84,1.12,.42,5)
save('torso')
box(0,0,0,11,3,6.8,7)
box(0,.9,3.1,4,2,1,4)
for s in [-1,1]:
    box(s*3,0,0,6.3,1.8,7.6,8,-s*8)
    box(s*3,.72,0,6.35,.8,7.75,9,s*7)
box(0,.12,4.1,2.4,2,1.5,9,22.5)
save('belt')
for s in [-1,1]:
    box(s*.77,-4,0,1.63,8.6,.7,9 if s<0 else 8,s*6)
    box(s*.97,-8.3,.08,1.6,2+s*.65,.76,9,s*5)
save('tie')
# Eyeless, vertically fluted skull, two individually modelled rows of teeth.
box(0,.5,0,5.45,5.5,5.6,0)
box(0,1.45,-.6,4.9,4.6,5.4,1)
box(0,1.28,2.1,4.75,3.6,2.4,0)
for i in range(-2,3):box(i*.86,1.5,3.1-abs(i)*.13,.77,3.95-abs(i)*.35,1.07,1 if i%2==0 else 0,-i*5)
for s in [-1,1]:
    box(s*2.15,-1.2,2.1,.95,3.15,2,2,-s*13)
    box(s*2.52,.9,-.1,.7,2.9,4,0,22.5,'x')
box(0,-1.28,3.03,4.35,2.05,1.4,5)
for i in range(-3,3):box((i+.5)*.63,-.85,3.77,.545,.76,.32,9 if i in (-3,2) else 1)
save('head')
box(0,-.87,1.3,4.25,1.46,3.8,0)
box(0,-1.16,2.52,3,1.2,2,1)
box(0,-.17,2.94,4.13,1,1.08,5)
box(0,.26,1.9,3.76,1.32,1.8,5)
for i in range(-3,3):box((i+.5)*.61,-.07,3.54,.527,.64,.37,9)
save('jaw')
# Four feather fans, winding segmented occipital appendage.
for s,k in [(-1,'a'),(1,'b')]:
    for high in [True,False]:
        box(s*2,.14,0,4.6,.7,.79,0,5*s)
        for i in range(6 if high else 3):
            length=(7.7 if high else 7.5)-i*.69
            box(s*(3+length*.49),(.95 if high else .42)-i*.48,-i*.08,length,.86,.78,1 if i%2==0 else 0,s*((13 if high else 8)-i*3))
            box(s*(3+length),(2.04 if high else 1.06)-i*.67,-i*.08,1.65,.52,.58,1,s*(24-i*4))
        save(('upper' if high else 'lower')+k)
for i,r in enumerate([2.8,2.39,1.94,1.46,1,.51]):
    box(0,0,-1.88,1.92*r,1.55*r,4.34,0)
    box(0,0,-1.75,1.45*r,1.94*r,4.2,1)
    box(0,0,-3.76,r*1.79,r*1.55,.35,2)
    save('tail'+str(i))
for s,k in [(-1,'a'),(1,'b')]:
    box(0,-3,0,3.8,8,4,2)
    box(0,-.42,0,5.15,4.65,5.75,0)
    box(s*.69,-.62,.16,4.06,4.73,5,1,-s*15)
    box(0,-4,1.05,3.75,5.65,3.38,0,-s*8)
    box(0,-4,-1.16,3.87,6.11,2.87,0,s*9)
    save('arm'+k)
    box(0,-3.45,0,3.18,7.2,3.4,0)
    box(0,-1.71,0,3.89,4.51,4.24,0,8*s)
    if s<0:
        for i in range(7):
            w=4.28-.18*i
            box(0,-.75-i*1.01,0,w,1.06,w,9 if i%2 else 8,(-1)**i*8)
        box(-2,-3.6,0,.7,8,2.24,4)
        box(-2.17,-6.5,.33,1.18,1,4.2,5)
        for i in range(6):
            box(-2.23,-7.6-2*i,1+i*.09,.48,2.05,2.55-.33*i,3)
            box(-2.23,-7.6-2*i,2.31-i*.065,.54,2.05,.4,14)
        box(-2.23,-19.46,1.87,.36,2,.58,14,-11,'x')
    box(0,-7,0,3.64,.55,3.8,4)
    save('fore'+k)
    box(0,-1,0,2.66,2.3,2.8,0)
    for i in range(4):
        box(.03,-2.6,(i-1.5)*.72,1.9,1.7,.64,1,s*16)
        box(-s*.62,-3.29,(i-1.5)*.72,1.65,.82,.62,2,-s*20)
    box(-s*1.25,-1.5,1,.93,2,1,0,-s*22.5)
    save('fist'+k)
    box(0,-5.1,0,6.04,10.3,6.57,7)
    box(s*.21,-7,0,6.44,5.52,6.98,6,-s*6)
    for i in range(4):box((i-1.5)*1.47,-5,3.17,1.47,9.1,.72,6 if i%2 else 7,s*(i-2)*3)
    box(0,-10,0,5.66,2.47,5.97,7)
    save('thigh'+k)
    box(0,-3.1,0,3.85,6.25,4.18,0)
    box(0,-3.7,-.68,4.12,4.8,3.8,1)
    box(0,-6.27,0,2.65,5.37,3.02,0)
    box(0,-7.59,0,3.38,.55,3.84,4)
    save('calf'+k)
    box(0,-.87,1.07,4,2,5.87,0)
    box(0,-.24,.35,3.25,2.12,4,1)
    for i in range(5):box(s*(i-2)*.79,-1.2,4.03-.15*i,.74,1.47,2.4-.17*i,1)
    save('foot'+k)
# Eight spokes, fluted boss and eight faceted gold orbs. The ritual has a separate backlit disc.
for seal in [False,True]:
    def gold(t):return 15 if seal else t
    for i in range(32):
        a=i*pi/16
        deg=((i*11.25+45)%90)-45
        w,d=(1.46,.51) if (i+4)//8%2==0 else (.51,1.46)
        box(7*sin(a),0,7*cos(a),w,.47,d,gold(10),deg,'y')
        if i%4==0:
            x,z=7*sin(a),7*cos(a)
            box(x/2,0,z/2,.38,.42,7,gold(10),i*11.25%180,'y') if i%16 in [0,4] else box(x/2,0,z/2,7,.42,.38,gold(10),i*11.25%180-90,'y')
            box(x,0,z,1.65,1.32,1.65,gold(10))
            box(x,0,z,1.33,1.65,1.36,gold(11))
            box(x,.69,z,1.34,.38,1.54,gold(11))
            box(x-.4,.85,z+.5,.6,.39,.59,gold(13))
    box(0,0,0,2.8,1.46,2.8,gold(10),45,'y')
    box(0,.66,0,2.22,.84,2.22,gold(11))
    box(0,-.76,0,1.34,1.34,1.34,gold(12))
    save('seal' if seal else 'wheel')
for i in range(8):box(0,i*.025,0,15,.13,15,5,i*5.625,'y')
save('pool')
# Procedural mono sound effects. No recorded assets or music.
import numpy as np
sr=44100
seed=np.random.default_rng(117)
events={}
def sound(key,duration,func):
    t=np.arange(round(duration*sr))/sr
    def noise(n):
        return np.interp(t,np.arange(int(duration*n)+2)/n,seed.standard_normal(int(duration*n)+2))
    def pulse(a,w):
        return np.exp(-((t-a)/w)**2)
    def metal(a):
        u=np.maximum(0,t-a)
        return (t>a)*sum(np.sin(2*pi*f*u)*np.exp(-u*(2+j)) for j,f in enumerate([578,967,1549,2237,3020]))/4
    def thud(a):
        u=np.maximum(0,t-a)
        return (t>a)*(np.sin(2*pi*(42*u+2.1*(1-np.exp(-u*42))))*np.exp(-u*6)+noise(3200)*np.exp(-u*36)*.45)
    signal=func(t,noise,pulse,metal,thud)*np.clip(t*150,0,1)*np.clip((duration-t)*9,0,1)
    signal=np.tanh(signal*.95).astype('<f4')
    assets['sounds/'+key+'.ogg']=subprocess.check_output(['ffmpeg','-loglevel','error','-f','f32le','-ar',str(sr),'-ac','1','-i','pipe:0','-c:a','libvorbis','-q:a','5','-f','ogg','pipe:1'],input=signal.tobytes())
    events[key]={'sounds':[{'name':'twixmaho:'+key,'attenuation_distance':30}]}
sound('ritual',4.4,lambda t,n,p,m,b: .37*n(112)*p(1.85,1.45)+.11*n(2200)*p(2.36,.55)+b(.12)+.6*b(.87)+m(1.35)+m(2.5)+1.2*b(2.67))
sound('wheel',1.72,lambda t,n,p,m,b: .32*n(2200)*p(.11,.1)+.57*m(.07)+m(.32)+.33*b(.33))
sound('cut',.92,lambda t,n,p,m,b: .42*n(1050)*p(.15,.12)+.24*n(8600)*p(.21,.063)+.5*b(.19)+.43*m(.18))
sound('crash',1.9,lambda t,n,p,m,b: b(.025)+.81*b(.16)+.72*n(380)*np.exp(-t*3.1)+.23*n(7500)*p(.27,.26))
sound('roar',1.93,lambda t,n,p,m,b: p(.74,.65)*(.26*n(450)+.06*n(5300)+sum(np.sin(i*(2*pi*(84*t-10*t*t)+1.2*np.sin(38*t)+.19*n(120)))/i**.64 for i in range(1,10))*.55))
sound('death',2.3,lambda t,n,p,m,b: .66*m(.05)+.4*n(180)*p(1,.75)+.14*n(4900)*p(1.4,.35)+b(1.58)+.31*np.sin(2*pi*(94*t-18*t*t)))
put('sounds',events)
prefix='assets/twixmaho/'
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
