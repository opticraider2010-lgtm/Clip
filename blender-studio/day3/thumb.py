import sys
from PIL import Image,ImageDraw,ImageFont,ImageEnhance
src,out,l1,l2=sys.argv[1:5]; im=Image.open(src).convert('RGB').resize((1080,1920),Image.LANCZOS); im=ImageEnhance.Color(im).enhance(1.12); d=ImageDraw.Draw(im); P=next(f for f in ('/System/Library/Fonts/Supplemental/Arial Rounded Bold.ttf','C:/Windows/Fonts/ARLRDBD.TTF') if __import__('os').path.exists(f))
def t(s,y,fs,c,w):
    f=ImageFont.truetype(P,fs)
    while d.textlength(s,font=f)>940: fs-=6; f=ImageFont.truetype(P,fs)
    d.text((540,y),s,font=f,fill=c,anchor='mm',stroke_width=w,stroke_fill=(18,16,22))
t('DAY 3',430,290,(255,214,50),24); t(l1,1500,150,(255,255,255),18); t(l2,1670,150,(255,255,255),18); im.save(out,quality=93)
