import json
from PIL import Image
K='/root/w/nowe/postacie/'
Z=1.13
P=dict(
tomasz="a real private detective about thirty eight, lean face, dark stubble and short goatee, tired pale grey eyes, straight nose, dark brown hair under a grey felt fedora with a black band, beige trench coat with the collar turned up, white shirt, dark burgundy striped tie. Cool white key light from the left, hat brim shading his forehead",
lena="a real young woman about twenty one, short turquoise blue dyed hair pulled up tight with blonde shaved sides, large thin hoop earrings, light green eyes, freckles, small silver pendant, worn dark zip-up hoodie jacket. Warm amber light from the left and pink neon rim light from the right",
nadia="a real woman about forty, slim face, chin-length ash blonde bob with grey strands, thin-framed glasses, tired worried eyes, faint wrinkles, muted red lips, dark burgundy wool cardigan coat over a striped cream and black turtleneck. Warm lamp light from the right",
bruno="a real Black man about fifty five, bartender, very short cropped greying hair, warm brown eyes, lined forehead, short stubble, grey-olive waistcoat with buttons over an open-collared olive shirt with sleeves. Teal neon rim light from the right, warm soft key light",
halski="a real man about sixty, company director, short thinning grey hair, lined face, pale blue eyes, thin lips, controlled cold look, grey tweed checked jacket over a dark burgundy shirt with open collar. Warm amber light from the right",
kania="a real police sergeant about fifty two, weathered lined face, grey sideburns, tired blue eyes, black police peaked cap with a leather visor, dark uniform shirt with epaulettes and a black tie. Warm light from the left, cold blue rim light from the right",
marek="a real man about forty, lean face with square jaw, very short cropped black hair, short greying beard, grey eyes, absent pensive look, zipped dark work jacket over a dark grey t-shirt. Cold blue rim light from the right, soft neutral key light",
wera="a real elegant woman about thirty five, film noir femme fatale, pale skin, dark hair pinned up under a wide-brimmed light grey hat with a dark red band tilted to one side, dark red lips, cold confident gaze, small earring, black coat with lapels over a dark burgundy blouse. Soft cool key light and a red rim light from the right")
O=json.load(open('/tmp/zi/arch/opisy.json'))
for n,t in P.items():
    O['p_'+n]=f"Cinematic film still, chest-up portrait of {t}. Three-quarter view, facing slightly left, looking toward the viewer, both eyes open, mouth closed, relaxed face. Real human face with natural skin pores, fine wrinkles, moist eyes with catchlights, individual hair strands and eyelashes, real creased fabric. Plain dark charcoal background. Neo-noir movie, shot on 35mm film, 85mm lens, shallow depth of field, sharp focus on the eyes."
    a=Image.open(f'{K}{n}/portret.webp').convert('RGBA');b=Image.new('RGBA',a.size,'#17191c');b.alpha_composite(a);b=b.convert('RGB');w,h=b.size
    b=b.crop((int(w*(.5-.5/Z)),int(h*(1-1/Z)*.45),int(w*(.5+.5/Z)),int(h*(1-1/Z)*.45+h/Z)))
    b.resize((832,1040),3).save(f'/tmp/zi/we/p_{n}.png')
json.dump(O,open('/tmp/zi/opisy.json','w'),ensure_ascii=False,indent=1)
