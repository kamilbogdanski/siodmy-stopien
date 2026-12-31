from PIL import Image
import sys,os
o=Image.new('RGB',(1840,1040))
for k,n in enumerate(sys.argv[1:7]):
    if os.path.exists(n+'.png'): o.paste(Image.open(n+'.png').convert('RGB').crop((190,60,1090,560)).resize((918,510)) if len(sys.argv)<6 else Image.open(n+'.png').convert('RGB').crop((290,100,990,650)).resize((610,480)),((k%2*922,k//2*515) if len(sys.argv)<6 else (k%3*615,k//3*485)))
o.save('g.png')
