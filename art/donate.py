"""TwixRPG • native 32px sprite source. Run from project root with Pillow."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from math import sin,cos,pi
from io import BytesIO
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
import json,hashlib

def pal(s):return ['#'+c for c in s.split()]
G=pal('103337 16654a 22a15f 65dd63 c5ff76 f3ffdb')
A=pal('142849 22518c 157eb1 19d5d6 87fff3 edffff')
Y=pal('492039 95452c db7a2f ffc04b fff49c fffff1')
P=pal('220f41 48206d 7632bc b062ff edaaff fdf1ff')
R=pal('480f39 932553 d53463 ff6368 ffb68e fff4dd')
S=pal('18152f 342958 51487d 847ea9 b2cbe4 fefffd')
K='#100c22'
W='#ffffff'
sprites={}
def reset():
 global im,d
 im=Image.new('RGBA',(32,32))
 d=ImageDraw.Draw(im)
reset()
def L(pts,c,w=1):d.line(pts,c,w,joint='curve')
def B(x,y,u,v,c):d.rectangle((x,y,u,v),c)
def C(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
def F(pts,c):d.polygon(pts,c)
def D(x,y,w,h,c):F([(x,y-h),(x+w,y),(x,y+h),(x-w,y)],c)
def star(x,y,p=Y,r=3):
 D(x,y,r-1,r,p[3]);L([x,y-r,x,y+r],p[4]);L([x-r+1,y,x+r-1,y],p[4]);d.point((x,y),W)
def gem(x,y,r,p):
 D(x,y,r,r+1,p[0]);D(x,y,r-1,r,p[2])
 F([(x,y-r),(x-r+1,y),(x,y+1),(x+r-2,y)],p[3])
 F([(x,y-r),(x-r+1,y),(x-1,y)],p[4]);L([x,y+1,x,y+r-1],p[1]);d.point((x-1,y-1),W)
def orb(x,y,r,p):
 for i,(dx,dy,dr) in enumerate([(0,0,0),(0,0,1),(0,-1,2),(-1,-2,3),(-2,-3,5)]):
  if r>dr:C(x+dx,y+dy,r-dr,p[i])
 L([x-r+2,y,x-r+3,y-3,x-r+5,y-4],W,2)
 L([x+2,y+r-2,x+4,y+r-3],p[3])
def leaf(x,y,q=1,p=G,z=1):
 def poly(coords,c):F([(x+q*a,y+z*b) for a,b in coords],c)
 poly([(0,0),(1,-6),(5,-9),(11,-10),(9,-4),(6,-1)],p[1])
 poly([(0,-1),(2,-6),(6,-8),(10,-9),(6,-4)],p[3])
 poly([(0,0),(4,-5),(9,-8),(5,-4)],p[4])
def stem(x,y,p=G):
 L([x,y,x-1,y-6,x+2,y-12],p[1],4);L([x-1,y,x-2,y-6,x+1,y-12],p[4])
 leaf(x,y-6,-1,p);leaf(x,y-3,1,p)
def ring(x,y,r,p):
 for i in range(3):d.arc((x-r+i,y-r+i,x+r-i,y+r-i),0,360,p[[1,3,4][i]])
def save(id):
 # one-pixel silhouette, no semi-transparent edge pixels
 a=im.getchannel('A');out=Image.new('RGBA',im.size,K);out.putalpha(a.filter(ImageFilter.MaxFilter(3)))
 out.alpha_composite(im)
 assert id not in sprites and a.getbbox()
 sprites[id]=out
 reset()
def shaft(p=S,end=22):
 for ofs,col,w in [(0,K,6),(0,p[1],4),(-1,p[3],2),(-2,p[4],1)]:
  L([3,28+ofs,end,31-end+ofs],col,w)
 for a in (5,12,end-3):
  L([a-2,29-a,a+2,33-a],Y[1],3);L([a-2,28-a,a+2,32-a],Y[3],2)
 gem(4,27,3,Y)

from pathlib import Path
def badge(p=P):
 for r,c in [(13,p[0]),(12,p[3]),(11,p[4]),(10,p[1]),(9,p[0])]:C(16,16,r,c)
 d.arc((5,5,27,27),195,285,W,2)
 d.arc((4,4,28,28),15,95,p[2],2)
def stroke(coords,p):
 for width,col in [(7,K),(5,p[1]),(3,p[3]),(1,p[5])]:L(coords,col,width)
def crown():
 for offset,c in [(2,Y[0]),(1,Y[2]),(0,Y[4])]:
  F([(x,y+offset) for x,y in [(4,10),(11,15),(16,5),(21,15),(28,10),(24,23),(8,23)]],c)
 B(8,19,24,24,Y[1]);B(8,20,24,22,Y[3]);L([9,20,23,20],Y[4])
 for x,y in [(4,10),(16,5),(28,10)]:gem(x,y,3,P)
 gem(16,19,5,P)
crown();star(26,5);save('ranks')
def chest(p,q):
 for x,y,w,h,c in [(3,10,26,16,p[0]),(4,8,24,17,p[2]),(6,6,20,18,p[3]),(7,8,18,15,p[1])]:
  B(x,y,x+w-1,y+h-1,c)
 B(7,8,24,12,p[2]);L([7,8,23,8],p[4],2)
 for x in [6,23]:
  B(x,8,x+2,24,q[2]);B(x,8,x,23,q[4])
 B(3,14,28,17,K);B(4,14,27,15,q[3]);gem(16,16,5,q)
chest(P,Y);star(24,5);save('items')
badge(Y);B(9,9,23,13,Y[3]);B(14,13,18,23,Y[3]);L([9,9,22,9],W);L([14,13,14,22],Y[4]);star(26,7,P);save('coin')
badge();orb(16,12,5,Y);d.pieslice((8,18,24,32),180,360,P[3]);L([11,21,15,19,19,19],P[4],2);gem(16,22,3,Y);save('profile')
gem(11,18,5,P);gem(22,19,5,A);gem(16,13,7,P);star(23,5);save('shard')
for k,(name,p) in enumerate(zip(['coal','iron','gold','diamond','emerald','netherit'],[S,pal('36304b 526285 82a2bf bcd2ed ecffff ffffff'),Y,A,G,P])):
 q=Y if k>=3 else P
 for side in [-1,1]:
  for t in range(1+k//2):
   x=16+side*(12+t); y=11+t*5
   F([(16,16),(x,y-5),(x-side*2,y+2),(16,23)],q[2])
   L([x,y-5,x-side*2,y,16,20],q[4],2)
 for sz,c in [(11,p[0]),(10,p[3]),(9,p[4]),(8,p[1]),(7,p[0])]:
  F([(16,15-sz),(16+sz,15-sz//2),(16+sz-2,16+sz//2),(16,17+sz),(18-sz,16+sz//2),(16-sz,15-sz//2)],c)
 if k<3:
  F([(9,16),(13,11),(21,11),(23,16),(19,20),(11,20)],p[2])
  F([(9,16),(13,11),(21,11),(18,16)],p[4]);L([13,12,19,12],W)
  F([(18,16),(21,12),(23,16),(19,19)],p[1])
 else:gem(16,15,7,p)
 for i in range(k%3+1):star(16-4*(k%3)+8*i,25,q,2)
 if k>=3:star(16,5,Y,4)
 if k==5:gem(16,15,3,R)
 save(name)
for name,p,num in [('7d',A,'7'),('15d',P,'15')]:
 B(4,7,27,26,p[0]);B(5,8,26,24,p[3]);B(6,11,25,23,p[0]);B(5,7,26,10,p[4])
 for x in [9,20]:B(x,4,x+2,9,Y[2]);B(x,4,x,8,Y[4])
 for i,ch in enumerate(num):
  for row,pattern in enumerate({'7':['111','001','010','010','010'],'1':['010','110','010','010','111'],'5':['111','100','111','001','111']}[ch]):
   for col,v in enumerate(pattern):
    if v=='1':
     x=13-(len(num)-1)*4+i*8+col*2;y=13+row*2;B(x,y,x+1,y+1,p[4])
 save(name)
stroke([(16,16),(10,10),(6,10),(3,13),(3,19),(6,22),(10,22),(22,10),(26,10),(29,13),(29,19),(26,22),(22,22),(16,16)],Y);gem(16,16,4,P);star(23,6);save('forever')
ring(16,12,8,S);B(5,12,27,26,R[0]);B(6,13,26,24,R[2]);B(6,13,26,15,R[4]);C(16,18,3,K);B(15,18,17,23,K);save('lock')
for name,p,lines in [('confirm',G,[[8,16,14,22,24,10]]),('cancel',R,[[10,10,22,22],[10,22,22,10]]),('back',A,[[11,15,20,15,24,19,24,23],[16,8,8,15,16,22]])]:
 badge(p)
 for line in lines:stroke(line,p)
 save(name)
B(7,4,23,27,Y[2]);B(8,4,22,25,Y[4]);B(5,4,24,7,Y[3]);B(6,4,23,5,W)
for y in (10,14,18):B(10,y,19,y+1,Y[1])
orb(22,22,7,P);gem(22,22,4,Y);save('total')
shaft(P)
for i,c in enumerate([P[0],P[2],P[3],P[4]]):
 L([6+i,3+i,14,3+i,21,6+i,26-i,12,28-i,19,27-i,24-i],c,3)
gem(21,9,5,P);star(10,9);save('pickaxe')
shaft(R)
for flip in [False,True]:
 for k,c in enumerate([Y[4],Y[3],R[2],R[0]]):
  pts=[(5+k,4+k),(14,2+k),(23,5+k),(19,12),(14,14-k),(13,9-k),(8+k,7)]
  F([(31-y,31-x) if flip else (x,y) for x,y in pts],c)
gem(21,10,6,Y);gem(21,10,3,R);save('axe')
shaft(G,13)
F([(9,18),(23,3),(29,2),(28,9),(14,23)],G[2]);F([(9,18),(23,3),(29,2),(12,20)],G[4])
L([11,18,24,4,27,3],W);L([14,20,27,7],G[3],2);stroke([5,15,16,26],Y);gem(11,20,4,G);star(19,6);save('sword')
for n,(name,p) in enumerate(zip(['basic','advanced','hybrid','perfect'],[S,A,G,P])):
 chest(p,Y if n==3 else p)
 for t in range(n+1):gem(16-3*n+6*t,7,3,Y if n==3 else p)
 if n==3:star(25,4)
 save('cell_'+name)

assert len(sprites)==26
path=Path('TwixRPG-Full.zip')
with ZipFile(path) as old:files={f:old.read(f) for f in old.namelist()}
def js(data):return json.dumps(data,indent=2).encode()
for key,sprite in sprites.items():
 base='assets/donateshop/'
 ref='donateshop:item/shop/'+key
 files[base+'items/shop/'+key+'.json']=js({'model':{'type':'minecraft:model','model':ref}})
 style='handheld' if key in ('pickaxe','axe','sword') else 'generated'
 files[base+'models/item/shop/'+key+'.json']=js({'parent':'minecraft:item/'+style,'textures':{'layer0':ref}})
 buf=BytesIO();sprite.save(buf,'PNG')
 files[base+'textures/item/shop/'+key+'.png']=buf.getvalue()
tmp=path.with_suffix('.tmp')
with ZipFile(tmp,'w') as out:
 for name,data in files.items():out.writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
with ZipFile(tmp) as check:assert check.testzip() is None
tmp.replace(path)
print(hashlib.sha1(path.read_bytes()).hexdigest())
sheet=Image.new('RGB',(920,604),'#100c21');draw=ImageDraw.Draw(sheet)
font=ImageFont.truetype('DejaVuSans-Bold.ttf',20)
rows=[('Магазин','ranks items coin profile shard total'),('Привилегии','coal iron gold diamond emerald netherit'),('Управление','7d 15d forever lock back confirm cancel'),('Предметы','pickaxe axe sword cell_basic cell_advanced cell_hybrid cell_perfect')]
draw.text((28,24),'TwixRPG   /   DonateShop',font=ImageFont.truetype('DejaVuSans-Bold.ttf',28),fill='#efd1ff')
for i,(label,ids) in enumerate(rows):
 y=88+i*126
 draw.text((24,y+40),label,font=font,fill='#d4b4ff')
 for j,key in enumerate(ids.split()):
  x=184+j*104
  draw.rounded_rectangle((x,y,x+98,y+98),9,fill='#261b40',outline='#52347c',width=2)
  sheet.paste(sprites[key].resize((96,96),Image.Resampling.NEAREST),(x+1,y+1),sprites[key].resize((96,96),Image.Resampling.NEAREST))
sheet.save('DonateShop-preview.png')
