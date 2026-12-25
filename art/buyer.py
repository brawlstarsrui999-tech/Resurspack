"""Generate only the BuyerPlugin namespace in TwixRPG-Full.zip. Run from repo root."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from zipfile import ZipFile,ZipInfo,ZIP_DEFLATED
from io import BytesIO
from pathlib import Path
import json,hashlib

def palette(colors):return ['#'+c for c in colors.split()]
S=palette('14102a 30264e 554573 8980aa c2badd fffaff')
P=palette('280e49 4d2080 8036c5 b668fa edaaff fff5ff')
G=palette('073235 146151 20a269 76de66 c8ff82 f0ffdc')
Y=palette('532136 95452c db7a2f ffc04b fff49c fffff1')
A=palette('132747 245288 178fb7 19d5d6 87fff3 edffff')
R=palette('481036 9c264a d74950 fc7661 ffba86 fff1ce')
K='#100c22'
sprites={}
def L(pts,c,w=1):d.line(pts,c,w,joint='curve')
def B(x,y,u,v,c):d.rectangle((x,y,u,v),c)
def C(x,y,r,c):d.ellipse((x-r,y-r,x+r,y+r),c)
def F(pts,c):d.polygon(pts,c)
def D(x,y,w,h,c):F([(x,y-h),(x+w,y),(x,y+h),(x-w,y)],c)
def star(x,y,p):
 L([x,y-3,x,y+3],p[4]);L([x-2,y,x+2,y],p[4]);D(x,y,1,1,p[5])
def crystal(x,y,w,h,p):
 D(x,y,w,h,p[0]);D(x,y,w-1,h-1,p[2])
 F([(x-w+1,y),(x,y-h+1),(x+w-1,y),(x,y+2)],p[3])
 F([(x-w+1,y),(x,y-h+1),(x-1,y+1)],p[4]);L([x,y+2,x,y+h-2],p[1])
 L([x-w+2,y,x-1,y-h+2],p[5])
def icon(id):
 if id=='ore':
  crystal(10,17,6,8,P);crystal(22,16,5,8,A);crystal(16,13,7,10,A)
  F([(5,19),(12,17),(17,20),(23,17),(27,22),(21,26),(10,26)],S[1])
  L([6,20,12,18,17,21,23,18,26,21],S[3],2);L([10,25,17,25],P[2],2)
  D(18,23,2,2,A[3]);star(7,7,Y)
 elif id=='build':
  for i in range(3):
   y=8+6*i
   for a,b in ([(5,10),(11,20),(21,26)] if i==1 else [(5,15),(16,26)]):
    B(a,y,b,y+5,R[0]);B(a+1,y,b-1,y+3,R[2]);L([a+1,y,b-1,y],R[4]);B(a+1,y+1,a+2,y+2,R[3])
  F([(5,7),(9,4),(26,4),(26,7)],R[3]);L([6,7,10,4,25,4],Y[4]);L([16,7,19,4],R[1])
  star(23,7,Y)
 elif id=='loot':
  for a,b in [(7,25),(25,7)]:
   L([a,10,b,24],Y[1],5);L([a,9,b,23],Y[4],3)
   for x,y in [(a,9),(b,23)]:
    C(x,y+1,2,Y[4]);C(x+1,y-1,2,Y[5])
  C(16,13,9,S[1]);C(16,12,8,S[4]);C(15,11,7,S[5])
  B(11,16,21,22,S[4]);B(12,16,18,21,S[5])
  for x in (10,18):
   B(x,12,x+4,16,P[0]);B(x+1,14,x+2,15,P[3])
  for x in (14,17):B(x,20,x,22,S[2])
  D(16,18,1,2,S[0]);D(16,8,2,3,P[3])
 elif id=='farm':
  for x,y in [(9,10),(23,10),(16,5)]:
   L([16,26,x,y],Y[2],2)
   for i in range(3):
    u=x+(1 if x==9 else -1 if x==23 else 0)*i
    D(u,y+4*i,4,4,Y[2]);D(u,y+4*i-1,3,3,Y[3]);D(u-1,y+4*i-1,1,2,Y[4])
  for q in (-1,1):
   F([(16,26),(16+q*8,24),(16+q*11,16),(16+q*4,19)],G[2])
   L([16,25,16+q*10,17],G[4],2)
  B(12,22,20,24,R[2]);D(16,23,2,3,Y[4])
 elif id=='mobs':
  for i,p in enumerate([G[0],G[2],G[3]]):
   d.ellipse((6+i,8+i,25-i,26-i),p)
   d.ellipse((9+i,4+i,22-i,19-i),p)
  for x,y in [(13,8),(20,10),(9,18),(20,22),(12,23)]:D(x,y,2,2,G[1])
  L([10,12,12,8,15,6],G[5],2)
  B(12,13,14,16,G[0]);B(18,13,20,16,G[0]);B(15,16,17,19,G[0]);B(13,18,19,20,G[0])
  star(25,7,Y)
 elif id=='food':
  L([8,23,15,16],Y[1],6);L([8,23,15,16],Y[5],4)
  for x,y in [(7,22),(10,25)]:C(x,y,3,Y[4]);C(x,y-1,2,Y[5])
  for x,y,r in [(15,16,6),(19,12,8)]:
   C(x,y,r,Y[0]);C(x,y-1,r-1,R[1]);C(x-1,y-2,r-2,Y[2]);C(x-2,y-3,r-4,Y[3])
  for i in range(2):L([13+4*i,12-3*i,18+4*i,17-3*i],Y[1],2)
  star(9,8,Y)
 elif id=='info':
  for i,c in enumerate([Y[0],Y[3],Y[4],P[1],P[2]]):C(16,16,12-i,c)
  L([10,14,12,11,16,9],P[3],2)
  B(14,10,17,12,Y[5]);B(13,14,17,15,Y[5]);B(15,14,17,21,Y[5]);B(13,20,19,21,Y[5])
  star(24,7,Y)
 else:
  p=S if id.endswith('_disabled') else A
  def arrow(points,c):F([(31-x if id.startswith('next') else x,y) for x,y in points],c)
  arrow([(3,16),(15,4),(15,11),(26,11),(28,16),(26,22),(15,22),(15,28)],p[1])
  arrow([(4,15),(14,5),(14,12),(25,12),(27,16),(25,19),(14,19),(14,25)],p[2])
  arrow([(4,15),(14,5),(14,12),(25,12),(27,16),(5,16)],p[3])
  if p==A:
   arrow([(4,15),(14,5),(14,8),(7,15)],p[5])
   crystal(10 if id.startswith('next') else 21,16,4,5,P)
names=['prev','ore','build','loot','farm','mobs','food','info','next']
for id in names+['prev_disabled','next_disabled']:
 for active in ([False,True] if id in names[1:7] else [False]):
  img=Image.new('RGBA',(32,32));d=ImageDraw.Draw(img)
  if active:
   d.rounded_rectangle((1,1,30,30),6,P[0],Y[2],2)
   d.rounded_rectangle((2,2,29,29),5,None,Y[4])
   d.rounded_rectangle((3,3,28,28),4,None,P[2])
   D(16,28,4,2,Y[3]);D(16,28,2,1,Y[5])
  icon(id)
  out=Image.new('RGBA',img.size,K);out.putalpha(img.getchannel('A').filter(ImageFilter.MaxFilter(3)))
  out.alpha_composite(img)
  sprites[id+('_active' if active else '')]=out
root='assets/buyerplugin/'
path=Path('TwixRPG-Full.zip')
with ZipFile(path) as old:
 files={f:old.read(f) for f in old.namelist() if not f.startswith(root)}
meta=json.loads(files['pack.mcmeta'])
meta['pack']['description']='§dTwixRPG §7✦ §fRPGPlugin + DonateShop + Байер'
files['pack.mcmeta']=json.dumps(meta,ensure_ascii=False,indent=2).encode()
for id,img in sprites.items():
 model='buyerplugin:item/menu/'+id
 files[root+'items/menu/'+id+'.json']=json.dumps({'model':{'type':'minecraft:model','model':model}}).encode()
 files[root+'models/item/menu/'+id+'.json']=json.dumps({'parent':'minecraft:item/generated','textures':{'layer0':model}}).encode()
 data=BytesIO();img.save(data,format='PNG')
 files[root+'textures/item/menu/'+id+'.png']=data.getvalue()
with ZipFile(path.with_suffix('.tmp'),'w') as out:
 for f,data in files.items():out.writestr(ZipInfo(f),data,compress_type=ZIP_DEFLATED)
path.with_suffix('.tmp').replace(path)
print(hashlib.sha1(path.read_bytes()).hexdigest())
sheet=Image.new('RGB',(1010,412),'#100f20')
draw=ImageDraw.Draw(sheet)
def text(x,y,string,size,color):
 draw.text((x,y),string,color,font=ImageFont.truetype('DejaVuSans-Bold.ttf',size),anchor='mm')
text(505,41,'TwixRPG    ✦    Байер',30,'#ffe195')
for row in range(3):
 for i,id in enumerate(names):
  x=22+108*i;y=84+106*row
  if row==0:
   text(x+48,y-11,['Назад','Руда','Стройка','Добыча','Ферма','Мобы','Еда','Инфо','Вперёд'][i],16,'#e2d8ff')
  if (row==1 and i in (0,8)):id+='_disabled'
  if (row==1 and i in range(1,7)) or (row==2 and i==4):id+='_active'
  draw.rounded_rectangle((x,y,x+96,y+96),10,'#27203d','#423655')
  tile=sprites[id].resize((96,96),0)
  sheet.paste(tile,(x,y),tile)
sheet.save('Buyer-preview.png')
