import json
from PIL import Image
K='/root/w/nowe/grafika/film/'
D="a real private detective about thirty eight, lean face, dark stubble, grey felt fedora with a black band, beige trench coat with the collar turned up"
P=dict(
miasto=f"Rainy night street in a neo-noir city, seen from behind: {D}, walking away along a wet pavement past a glowing teal advertising light box with a white silhouette and the word PAMIĘĆ. Turquoise neon sign 'Pod Zerem' and a pink neon tube on a worn concrete wall, red glowing door window, black rubbish bags, tall apartment blocks with a few lit windows in the distance, puddles with neon reflections, mist.",
tuby="Dark cryogenic showroom at night with three tall glass cylinders in a row, each holding the same real human man about forty with very short black hair and short greying beard, dark work jacket, standing upright asleep with eyes closed, pale wet skin, floating in clear liquid with rising air bubbles. Thick glass, steel rims with turquoise ring lights, condensation, cold fog on the floor, neon sign PAMIĘĆ above, stained concrete walls, checkered tile floor with reflections.",
budka=f"Rainy night street: {D}, white shirt and burgundy tie, standing inside a red phone booth under a warm fluorescent lamp, holding a black telephone receiver to his ear, worried look. Raindrops running down the glass. Turquoise neon sign and pink neon tube on the concrete wall, red glowing door window, wooden doors, mist, wet surfaces.",
klatka=f"Stairwell of an old tenement at night, wide low angle: {D}, climbing worn concrete stairs with a wooden handrail and black iron balusters, his hand on the handrail, looking up. At the top on the landing stands a real man about sixty with short thinning grey hair, dark grey tweed jacket, waiting, looking down at him. Red neon number 5 and a red neon line, moonlight through a large window, peeling painted walls, dust in the air.",
kreda="Crime scene at night photographed from above: a chalk outline of a fallen man drawn on a worn blue and white checkered tile landing between concrete stairs with yellow painted edges, a grey fedora lying on a step. Rough hand-drawn chalk line, dirty cracked tiles, dust, wet footprints, cold blue moonlight.",
biuro=f"Detective office at night: {D}, seen from behind standing at a window with half-open venetian blinds, rain on the glass, teal and pink neon light coming through the slats, cigarette smoke in the light beams. In the foreground a heavy dark wooden desk with an old black rotary telephone, a glass bottle, a typewriter with paper, a glass, a green banker's lamp glowing warm. Poster with the word PAMIĘĆ on the wall, old cast iron radiator.",
twarz=f"Extreme close-up on the left side of the frame, three-quarter profile of {D}, white shirt and burgundy striped tie, looking down to the left, face half hidden in the shadow of the hat brim, dark room, out-of-focus venetian blinds with teal and dark red light on the right side of the frame, empty dark space on the right. Faint red light on his cheek. Very dark low-key lighting.")
O=json.load(open('/tmp/zi/opisy.json'))
for n,t in P.items():
    O['k_'+n]=f"Film still from a big-budget neo-noir movie. {t} Real people with natural anatomy and real skin, real materials with wear and texture. Anamorphic 35mm film, volumetric light, deep blacks, film grain, cinematic color grading."
    if n=='twarz':
        b=Image.open('/tmp/mh/twarz_tlo.png').convert('RGBA') if 0 else Image.new('RGBA',(1360,765),'#07090b')
        import random
        from PIL import ImageDraw,ImageFilter
        d=ImageDraw.Draw(b)
        for i in range(22): d.rectangle((560,60+i*30,1290,60+i*30+12),fill=(12,46,54) if 0 else (int(10+50*max(0,0)),44,52))
        d.rectangle((1000,60,1290,740),fill=None); b=b.filter(ImageFilter.GaussianBlur(7))
        a=Image.open(K+'t_cien.webp').convert('RGBA');c=Image.open(K+'t_swiatlo.webp').convert('RGBA');b.alpha_composite(a);e=Image.blend(b,Image.alpha_composite(b,c),.28);b=e.convert('RGB')
    else: b=Image.open(K+n+'.webp').convert('RGB')
    w,h=b.size;H=w*704/1280;b.crop((0,int((h-H)/2),w,int((h+H)/2))).resize((1280,704),3).save(f'/tmp/zi/we/k_{n}.png')
json.dump(O,open('/tmp/zi/opisy.json','w'),ensure_ascii=False,indent=1)
