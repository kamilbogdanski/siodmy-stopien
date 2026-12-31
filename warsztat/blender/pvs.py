from PIL import Image,ImageDraw
import sys
L=[l.strip() for l in open('/tmp/mh/pv.txt')]; L=[l for l in L if sys.argv[1] in l or (len(sys.argv)>3 and sys.argv[3] in l)]
im=[Image.open('/home/user/microsoft/microsoft-rocketbox/'+l).convert('RGB') for l in L]; print(len(L),im[0].size)
n=12;W=165;H=300;o=Image.new('RGB',(n*W,(len(L)+n-1)//n*H));d=ImageDraw.Draw(o)
for i,(l,m) in enumerate(zip(L,im)):
    m=m.crop((470,0,810,720)) if 0 else m.resize((512,288)).crop((174,0,338,288));x,y=i%n*W,i//n*H;o.paste(m,(x,y));d.text((x+2,y+H-12),l.split('/')[-1][:-4],fill='white')
o.save(sys.argv[2])
