from make import *
from reportlab.pdfgen import canvas
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont as RF
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from lxml import html as lh
from math import *
for name,f in [('F','fraunces/Fraunces_400Regular'),('D','dm-sans/DMSans_400Regular'),('B','dm-sans/DMSans_700Bold'),('M','dm-mono/DMMono_400Regular')]:
 fm.registerFont(RF(name,str(assets/'fonts'/(f+'.ttf'))))
fm.registerFontFamily('D',normal='D',bold='B',italic='D',boldItalic='B')
citecol='#a44422';ink='#173834'; green='#11493f'; grey='#45635d'; dark='#103f37'; rust='#a44422'; gold='#f6c26c'; line='#d3d9cd'; cream='#fcfaf2';pale='#e6eee5';sand='#f5e9d5';white='#fffdf5'
W,H=A4;left=36;wide=W-2*left;right=W-left
def hx(a):return colors.HexColor(a)
def cn(e):return e.get('class','').strip()
def txt(e):return ' '.join(e.text_content().split())
def tw(s,font='D',sz=12):return fm.stringWidth(s,font,sz)
def rect(x,y,w,h,co):
 if drawing:
  c.setFillColor(hx(co));c.rect(x,H-y-h,w,h,stroke=0,fill=1)
def ln(x,y,w,co=line,stroke=.7):
 if drawing:
  c.setStrokeColor(hx(co));c.setLineWidth(stroke);c.line(x,H-y,x+w,H-y)
def text(x,y,s,f='D',sz=11,col=ink,align='l'):
 if drawing:
  c.setFillColor(hx(col));c.setFont(f,sz)
  {'l':c.drawString,'r':c.drawRightString,'c':c.drawCentredString}[align](x,H-y-sz*.82,s)
 return y+sz*1.14
def link(x,y,w,h,d):
 if drawing:
  coords=(x,H-y-h,x+w,H-y)
  if d.startswith('#'):c.linkAbsolute('',d[1:],coords,thickness=0)
  else:c.linkURL(d,coords,relative=0,thickness=0)
def inline(e):
 s=es(e.text or '')
 for z in e:
  k=inline(z)
  if z.tag=='b':k='<b>'+k+'</b>'
  if cn(z)=='jump':k='<font color="#166655"><u>'+k+'</u></font>'
  if z.tag=='a':k='<link href="'+z.get('href')+'">'+k+'</link>'
  if cn(z)=='cite': k=f'<font name="M" size="9" color="{citecol}">'+k.replace(' · ','&#160;·&#160;')+'</font>'
  s+=k+es(z.tail or '')
 return s
def para(e,x,y,w,sz=11.6,font='D',co=ink,lead=1.30,align=0):
 s=e if type(e)==str else inline(e)
 pp=Paragraph(s,ParagraphStyle('normal',fontName=font,textColor=hx(co),fontSize=sz,leading=lead*sz,alignment=align,spaceBefore=0,spaceAfter=0,splitLongWords=0))
 _,h=pp.wrap(w,5000)
 if drawing: pp.drawOn(c,x,H-y-h)
 return y+h
def title(e,x,y,w,sz=28,col=ink):
 s=txt(e) if not isinstance(e,str) else e
 z=min(sz,(w-.1)/tw(s,'F',1))
 return text(x,y,s,'F',z,col)
def head(i,elem):
 text(left,21,'SAHARA','B',10,rust);text(left+46,21,'/   FIELD GUIDE','M',9.2,grey)
 link(left,15,150,22,'#p2')
 text(right,21,txt(elem[-1]).upper().replace(' / ','   /   '),'M',9,grey,'r')
 ln(left,40,wide)
def foot(i,e,src):
 if src is not None:para(src,left,778,wide,9.3,'D',grey)
 ln(left,798,wide)
 text(left,808,'RETURN TO CONTENTS','M',9,grey);link(left,800,130,22,'#p2')
 text(W/2,808,txt(e[1]).upper(),'M',8.8,grey,'c')
 if i>=6 and i<=17:link(W/2-120,800,240,22,'#p5')
 text(right,806,str(i).zfill(2),'M',12,green,'r')
def intro(e,y,k=1,cat=False):
 text(left,y,txt(e[0]).upper(),'M',10,rust);y+=18
 y=title(e[1],left,y,wide,27.7 if cat else 30.8)
 y=para(e[2],left,y+5,wide,(12.4 if cat else 13.3)*min(1.02,k),'D',grey,1.29)
 return y
def drawtable(e,x,y,w,k):
 tb=e[0]; rows=tb.xpath('.//tr'); n=len(rows[0]);lefted='left' in cn(tb)
 font=10.9*k
 if lefted:
  if n==2:pct=[.168,.832]
  elif i==30:pct=[.18,.385,.435]
  else:pct=[.17,.348,.482]
 else:
  mx=[max(tw(txt(r[j]),'B' if j==0 else 'D',font) if a>0 else tw(txt(r[j]).upper(),'M',8.8*k) for a,r in enumerate(rows)) for j in range(n)]
  extra=(w-sum(mx))/n;pct=[(val+extra)/w for val in mx]
  if i==33:pct=[.317,.197,.26,.226]
  if i==21:pct=[.28,.222,.498]
  if i==22:pct=[.24,.11,.235,.415]
  if i==5:pct=[.2,.3,.5]
 for j,r in enumerate(rows):
  more=cn(r)=='strong';bg=pale if j==0 else sand if more else None
  if drawing:mark=len(c._code)
  sz=font if j else 8.9*k
  xp=x;ys=[]
  for l,v in enumerate(r):
   msg=txt(v);f='M' if j==0 else 'B' if l==0 or more else 'D'
   if not j:msg=msg.upper()
   a=w*pct[l]
   use=min(sz,(a-12)/max(tw(unit,f,1) for unit in msg.split()))
   ys.append(para(es(msg),xp+6,y+5.9*k,a-12,use,f,ink if j else green,1.23,0 if lefted or l==0 else 2))
   xp+=a
  yy=max(ys)+5.9*k
  if bg and drawing:
   before=len(c._code);rect(x,y,w,yy-y,bg);c._code[mark:]=c._code[before:]+c._code[mark:before]
  ln(x,yy,w)
  y=yy
 return y
def basemap(e,x,y,w):
 m=w/698
 for q in e.xpath('.//svg/*'):
  f=q.get('fill',dark)
  if not drawing:continue
  if q.tag=='rect':rect(x,y,w,m*324,f)
  if q.tag=='polygon':
   a=c.beginPath()
   for idx,pt in enumerate(q.get('points').split()):
    xx,yy=map(float,pt.split(','));(a.lineTo if idx else a.moveTo)(x+xx*m,H-y-yy*m)
   a.close();c.setFillColor(hx(f));c.setStrokeColor(hx('#b48b56'));c.setLineWidth(.55);c.drawPath(a,stroke=1,fill=1)
  if q.tag=='path':
   yy=float(q.get('d').split()[1]);c.setDash(2,4);ln(x+24*m,y+yy*m,673*m,'#a4a68e',.4);c.setDash()
  if q.tag=='circle':
   xx,yy=map(float,[q.get('cx'),q.get('cy')]);c.setFillColor(hx(f));c.circle(x+m*xx,H-y-m*yy,10.5*m,stroke=0,fill=1)
  if q.tag=='text':
   xx,yy=map(float,[q.get('x'),q.get('y')]);sz=float(q.get('font-size','12'));ff='B' if q.get('font-weight') else 'M'
   text(x+xx*m,y+m*(yy-.82*sz),txt(q),ff,m*sz,white if f=='white' else f,{'middle':'c','end':'r'}.get(q.get('text-anchor'),'l'))
 return para(e[-1],x,y+m*324+4,w,9.2,'D',grey,1.22)
def renderblock(e,x,y,w,k,inv=False):
 global citecol
 cl=cn(e);t=e.tag;co=white if inv else ink;subco='#dceae3' if inv else grey
 if cl=='intro':return intro(e,y,k)
 if cl=='ratio':
  sc=w/698
  for q in e.xpath('.//svg/*'):
   X=x+float(q.get('x'))*sc;Y=y+float(q.get('y'))*sc
   if q.tag=='rect':rect(X,Y,sc*float(q.get('width')),sc*float(q.get('height')),q.get('fill'))
   if q.tag=='text':
    sz=float(q.get('font-size'))*sc
    text(X,Y-.82*sz,txt(q),'B' if q.get('font-weight')=='700' else 'D',sz,ink)
  return para(e[-1],x,y+sc*148+5,w,9.3,'D',grey,1.24)
 if cl=='plate':return basemap(e,x,y,w)
 if cl=='tablewrap':return drawtable(e,x,y,w,k)
 if cl=='row':
  ln(x,y,w); a=(.302 if i==4 else .258)*w;yy=y+9*k
  pt=10.5 if i==4 else 11.9
  if i==4:z=para(txt(e[0]),x,yy,a-6,11.1*k,'B',green,1.2)
  else:z=para(es(txt(e[0])),x,yy,a-10,15*k,'F',green,1.10)
  return max(z,para(e[1],x+a,yy,w-a,pt*k,'D',ink,1.29))
 if cl=='bar':
  label,track,end=e
  styles=track[0].get('style').split(';');col=styles[1].split(':')[1];pw=float(styles[0].split(':')[1][:-1])/100
  text(x,y+3,txt(label),'D',10.7*k,ink)
  lnw=w-167;rect(x+98,y+1,lnw,15*k,'#dde3d8');rect(x+98,y+1,max(1.6,pw*lnw) if pw else 0,15*k,col)
  text(x+w,y+2,txt(end),'B',10.9*k,ink,'r')
  return y+17*k
 if cl in ['box','highlight','ochre','three highlight']:
  if drawing:mark=len(c._code)
  h=cl in ['highlight','three highlight'];z=y+13*k;a=15*k;bg=dark if h else (pale if cl=='box' else sand)
  if cl.startswith('three'):z=columns(e,x+a,z,w-2*a,k,h)
  else:
   if h:citecol=gold
   if e[0].tail:
    z=renderblock(e[0],x+a,z,w-2*a,k,h)+5*k
    z=para(inline(e).split('</span>')[-1] if False else inline_after(e),x+a,z,w-2*a,11.55*k,'D',white if h else ink,1.29)
   else:
    for s,q in enumerate(e):
     if s:z+=5.2*k
     z=renderblock(q,x+a,z,w-2*a,k,h)
  z+=13*k
  if h:citecol=rust
  if drawing:
   m=len(c._code);rect(x,y,w,z-y,bg);c._code[mark:]=c._code[m:]+c._code[mark:m]
  return z
 if cl=='label':
  return text(x,y,txt(e).upper(),'M',9.4*k,gold if inv else grey)
 if cl=='big':
  return title(e,x,y,w,24.8*k,co)
 if cl=='sm':return para(e,x,y,w,10.5*k,'D',subco,1.28)
 if cl=='math':return para(e,x,y,w,10.5*k,'M',co,1.3)
 if cl=='note':return para(e,x,y,w,9.7*k,'D',subco,1.26)
 if t=='p':return para(e,x,y,w,11.9*k,'D',co,1.31)
 if t=='h3':return title(e,x,y,w,17.8*k,co)
 if cl=='indexitem':
  text(x,y+5,txt(e[0]),'D',11.1*k);text(x+w,y+5,txt(e[1]),'M',10*k,rust,'r')
  ln(x,y+22*k,w);link(x,y,w,22*k,e.get('href'));return y+22*k
 if cl.startswith(('two','three')):
  if cl.endswith('line'):ln(x,y,w,green,1.35);y+=9
  return columns(e,x,y,w,k,inv)
 if cl=='rule':ln(x,y,w);y+=11
 for j,q in enumerate(e):
  if j:y+=(7 if cl=='mkey' else 1 if cn(q)=='indexitem' else 5.2)*k
  y=renderblock(q,x,y,w,k,inv)
 return y
def columns(e,x,y,w,k,inv):
 a=(w-(len(e)-1)*16)/len(e)
 return max(renderblock(q,x+j*(a+16),y,a,k,inv) for j,q in enumerate(e))
def inline_after(e):
 s=inline(e)
 return s[len(inline(e[0])):]
def maincontent(pg,k=1,pad=1):
 y=55
 for j,e in enumerate(pg[1]):
  if j:
   a=cn(e)
   y+=(8 if a=='note' else 11 if a in ['row','tablewrap','mkey','plate'] else 15)*pad
  y=renderblock(e,left,y,wide,k)
 return y
def catcontent(pg,hh):
 y=intro(pg[1][0],55,1,True)+11
 cell=(770-y)/6
 for a in pg[1][1]:
  ln(left,y,wide)
  z=y+10.5;xx=left+35;w=wide-35
  text(left,z,txt(a[0]),'F',17.6,rust)
  tag=a[1][0][0][1];tc=cn(tag).split()[-1];bg,fg={'start':('#dcebdc','#174e3c'),'trial':('#f4e3bf','#764312'),'model':('#dfecef','#144e65'),'reject':('#f3ded4','#893916')}[tc]
  title(a[1][0].text,xx,z,w-193,16.0)
  para(a[1][0][0][0],right-192,z+2,108,9.3,'D',grey,1.15,2)
  rect(right-75,z-.7,75,15.2,bg);text(right-37.5,z+2,txt(tag).upper().replace(' / ',' / '),'M',9.3,fg,'c')
  q=para(a[1][1],xx,z+20,w,11.55*hh,'D',ink,1.24)
  q=para(a[1][2],xx,q+3,w,10.38*hh,'D',grey,1.22)
  if q>y+cell-3 and drawing:raise OverflowError(f'Proposal {txt(a[0])}, page {i}')
  y+=cell
def refcontent(pg):
 y=intro(pg[1][0],55,.94)+12
 step=(784-y)/17
 for r in pg[1][1]:
  ln(left,y,wide)
  if drawing:c.bookmarkHorizontalAbsolute(r.get('id'),H-y+16)
  text(left,y+8,txt(r[0]),'M',11.4,rust)
  s=txt(r[1][0]);text(left+32,y+6,s,'B',min(11.9,(wide-61)/tw(s,'B',1)))
  s=txt(r[1][1]);text(left+32,y+22,s,'D',min(10.3,(wide-60)/tw(s,'D',1)),grey)
  text(right,y+10,'GO','M',9.5,green,'r'); link(left,y,wide,step,r.get('href'));y+=step
def book():
 global c,drawing,i
 c=canvas.Canvas(str(pdf),pagesize=A4,pageCompression=1,invariant=1)
 c.setTitle('A greener Sahara? | 72 proposals and a water budget');c.setAuthor('ChatGPT');c.setSubject('Fourth edition | Landscape restoration and water budgets')
 for i,buf in enumerate(pages,1):
  pg=lh.fromstring(buf);drawing=True;rect(0,0,W,H,cream);c.bookmarkPage('p'+str(i))
  if i==1:
   c.addOutlineEntry('A greener Sahara?','p1')
   rect(0,0,W,H,dark);text(left,36,'SAHARA LAB   /   FOURTH EDITION   /   DECEMBER 2026','M',10,gold)
   text(left,75,'A greener','F',65,cream)
   text(left,138,'Sahara?','F',65,cream)
   para(pg[0][-1],left,227,wide-10,17.8,'D','#e5ebdf',1.31)
   c.drawImage(str(assets/'sahara.jpg'),0,H-313-W*2/3,W,W*2/3)
   para(pg[2][0],left,751,wide-116,11.5,'D','#d8e6dc',1.33)
   text(right,755,'Explore','F',23,cream,'r');link(right-110,741,110,47,'#p2')
  else:
   c.addOutlineEntry(str(i).zfill(2)+'   '+txt(pg[1][0][1]),'p'+str(i));head(i,pg[0])
   src=pg[2] if cn(pg[2])=='sources' else None;foot(i,pg[-1],src)
   if 'cat' in cn(pg):catcontent(pg,1)
   elif 'reference' in cn(pg):refcontent(pg)
   else:
    target=766 if src is not None else 780
    drawing=False
    lo=.84;hi=1.045
    for _ in range(12):
     k=(lo+hi)/2
     if maincontent(pg,k,k)>target:hi=k
     else:lo=k
    k=lo;z=maincontent(pg,k,k);pad=k
    while z<target-8 and pad<1.53:
     pad+=.035;z=maincontent(pg,k,pad)
    drawing=True;z=maincontent(pg,k,pad)
    print('page',i,'scale',round(k,3),'space',round(pad,3),'end',round(z), 'max',target)
    if z>target+3:raise OverflowError(f'Page {i} reaches {z}')
  c.showPage()
 c.save()
if __name__=='__main__':book()

