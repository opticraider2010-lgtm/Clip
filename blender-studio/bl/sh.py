import sys,glob; from PIL import Image
F=sorted(glob.glob('st/*.jpg')); F=[f for f in F if not sys.argv[1:] or any(a in f for a in sys.argv[1:])]; w,h=400,711; I=Image.new('RGB',(w*min(4,len(F)),h*((len(F)+3)//4)))
for i,f in enumerate(F): I.paste(Image.open(f).resize((w,h)),(i%4*w,i//4*h))
I.save('sheet.jpg',quality=90)
