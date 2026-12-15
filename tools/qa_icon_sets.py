import json, os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cairosvg, jsonschema
from build_icon_sets import SETS, OUT
from PIL import Image
import io
errors=[]
# JSON schema validation against project schema (read-only)
schema=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..',
 'skills/instructions/references/icon-config.schema.json')))
for jf in sorted(glob.glob(os.path.join(OUT,'json','*.json'))):
    try:
        jsonschema.validate(json.load(open(jf)), schema)
        print('JSON OK', os.path.basename(jf))
    except Exception as e:
        errors.append(f'{jf}: {e.message if hasattr(e,"message") else e}')
# SVG parse + render at 16/24, ink check
inks=[]
for variant in ('svg-outline','svg-duotone'):
    files=glob.glob(os.path.join(OUT,variant,'*','*.svg'))
    assert len(files)==84, (variant,len(files))
    for f in files:
        raw=open(f).read()
        if 'viewBox="0 0 24 24"' not in raw: errors.append(f+': viewBox')
        if '#fff' in raw.lower() or '<image' in raw: errors.append(f+': forbidden')
        png=cairosvg.svg2png(bytestring=raw.replace('currentColor','#000').encode(),
                             output_width=96, output_height=96)
        img=Image.open(io.BytesIO(png)).convert('RGBA')
        alpha=img.split()[3]
        ink=sum(1 for p in alpha.getdata() if p>40)/(96*96)
        if variant=='svg-outline': inks.append((round(ink*100,1), os.path.relpath(f,OUT)))
inks.sort()
print('outline ink %: min',inks[0],'median',inks[len(inks)//2],'max',inks[-1])
print('lightest:',inks[:4]); print('heaviest:',inks[-4:])
print('ERRORS',len(errors)); [print(' ',e) for e in errors]
json.dump({'errors':errors,'ink_min':inks[0],'ink_median':inks[len(inks)//2],'ink_max':inks[-1]},
          open(os.path.join(OUT,'qa-report.json'),'w'),ensure_ascii=False,indent=2)
