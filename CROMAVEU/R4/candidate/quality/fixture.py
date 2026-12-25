import random
from quality_lab import digest
def screen(style,family,variant,project="fixture"):
 r=random.Random(7021+style*10331+family*101+variant);w,h=800,600
 col=[("#f6f3f0","#6a221b"),("#151d2b","#ecf6ff"),("#f5f9ff","#1d3260")][style]
 cs=[]
 n=[8,18,12][style]
 for i in range(n):
  if style==0:x=40+(i%2)*370;y=30+(i//2)*130;cw=330;ch=95;role="heading" if i%3==0 else "body";font=28 if role=="heading" else 18
  elif style==1:x=20+(i%4)*194;y=25+(i//4)*105;cw=178;ch=88;role="graphic" if i%3 else "control";font=14
  else:x=180+(i%2)*215;y=25+(i//2)*90;cw=195;ch=55;role="control" if i%3 else "heading";font=16 if role=="control" else 24
  shift=r.randint(-5,5);cs.append({"id":"c"+str(i),"role":role,"box":[x+shift,y+r.randint(-3,3),cw+r.randint(-12,12),ch+r.randint(-6,6)],"fg":col[1],"bg":col[0],"font_px":font+r.randint(-1,1),"bold":role=="heading","solid_background":True,"text":"Synthetic","focus_visible":True})
 return {"project":project,"viewport":[w,h],"components":cs,"assets":[],"motion":[],"brand":[col[0],col[1]]}
def corpus():
 train=[];labels={};hold=[]
 for style in range(3):
  for family in range(6):
   for variant in range(4):
    s=screen(style,family,variant);i="source-"+digest(s)[:24]
    if family<4:train.append({"id":i,"source_kind":"synthetic_generated","source_sha256":digest(s),"authorized":True,"screen":s});labels[i]=style
    else:hold.append((s,style))
 return train,labels,hold

