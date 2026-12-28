from PIL import Image,ImageDraw
K=(28,20,24,255); W=(255,255,255,255)
def face(n,f,S=4):
    im=Image.new('RGBA',(512*S//4*4,512*S//4*4),(60,30,30,0)); d=ImageDraw.Draw(im); s=im.width/100
    E=lambda x,y,rx,ry,c:d.ellipse([(x-rx)*s,(y-ry)*s,(x+rx)*s,(y+ry)*s],fill=c)
    def L(p,w,c=K): d.line([(x*s,y*s) for x,y in p],fill=c,width=int(w*s),joint='curve'); [E(x,y,w/2,w/2,c) for x,y in (p[0],p[-1])]
    def eye(x,y,r=11,px=0,py=0,pr=5): E(x,y,r+1.8,r*1.12+1.8,K); E(x,y,r,r*1.12,W); E(x+px,y+py,pr,pr*1.1,K); E(x+px-pr*.35,y+py-pr*.4,pr*.3,pr*.3,W)
    f(E,L,eye,d,s); im.resize((512,512),Image.LANCZOS).save(f'bl/f_{n}.png')
def drop(E,x,y): E(x,y,3.6,5,(120,205,255,255)); E(x,y-4.5,1.8,3,(120,205,255,255)); E(x-1,y+1,1,1.5,W)
def teeth(d,s,x0,y0,x1,y1,n):
    d.rounded_rectangle([x0*s,y0*s,x1*s,y1*s],radius=4*s,fill=W,outline=K,width=int(2.4*s))
    for i in range(1,n): x=(x0+(x1-x0)*i/n)*s; d.line([(x,y0*s),(x,y1*s)],fill=K,width=int(1.3*s))
    d.line([(x0*s,(y0+y1)/2*s),(x1*s,(y0+y1)/2*s)],fill=K,width=int(1.3*s))
def squeeze(E,L,eye,d,s):
    L([(17,36),(36,45),(17,53)],4.2); L([(83,36),(64,45),(83,53)],4.2); L([(17,25),(37,31)],4); L([(83,25),(63,31)],4); teeth(d,s,33,68,67,82,5); drop(E,90,30)
def sleep(E,L,eye,d,s): L([(17,45),(26,51),(36,45)],4); L([(64,45),(74,51),(83,45)],4); L([(43,72),(50,76),(57,72)],3.6)
def peek(E,L,eye,d,s): eye(28,45,13,2,-5,5.5); L([(15,24),(38,21)],4.2); L([(83,40),(64,47),(83,54)],4.2); L([(83,30),(63,35)],4); L([(38,76),(45,73),(53,77),(61,74)],3.8); drop(E,90,28)
def shock(E,L,eye,d,s): eye(28,43,14,0,-3,3.4); eye(72,43,14,0,-3,3.4); L([(14,21),(36,16)],4); L([(86,21),(64,16)],4); E(50,78,8,10,K); E(50,81,5,6,(200,60,70,255)); drop(E,92,32)
def scream(E,L,eye,d,s): eye(28,37,14,0,-2,3); eye(72,37,14,0,-2,3); L([(13,20),(36,11)],4.4); L([(87,20),(64,11)],4.4); E(50,75,19,19,K); E(50,83,13,9,(215,65,75,255)); d.rectangle([39*s,58*s,61*s,63*s],fill=W); drop(E,8,40); drop(E,93,44)
def grin(E,L,eye,d,s):
    eye(28,45,11,1,5,6); eye(72,45,11,-1,5,6); L([(16,27),(38,30)],4); L([(84,24),(63,28)],4); d.chord([30*s,56*s,70*s,88*s],0,180,fill=K); d.chord([33*s,64*s,67*s,80*s],0,180,fill=W)
def chew(E,L,eye,d,s):
    eye(28,40,9,0,0,5); eye(72,40,9,0,0,5); d.rectangle([14*s,26*s,86*s,35*s],fill=(0,0,0,0)); L([(17,35),(39,35)],4); L([(61,35),(83,35)],4); E(26,68,9,7,(235,140,120,150)); E(74,68,9,7,(235,140,120,150)); L([(42,82),(50,79),(58,82)],3.6)
for n,f in dict(squeeze=squeeze,sleep=sleep,peek=peek,shock=shock,scream=scream,grin=grin,chew=chew).items(): face(n,f)
