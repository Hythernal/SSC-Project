"""Extract plotted line samples only; no material fitting or normalization."""
from pathlib import Path
import argparse
import json, hashlib
import numpy as np
from PIL import Image, ImageDraw

HERE=Path(__file__).resolve().parent
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--image-path',type=Path,default=HERE/'performance-p9-image1.png')
parser.add_argument('--output-dir',type=Path,default=HERE)
args=parser.parse_args()
OUT=args.output_dir; OUT.mkdir(parents=True,exist_ok=True)
im=Image.open(args.image_path).convert('RGB')
a=np.asarray(im).astype(int)
r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
masks={'F':(r>180)&(r>g*1.35)&(r>b*1.35),
       'R':(b>160)&(b>r*1.35)&(b>g*1.12),
       'G':(g>140)&(g>r*1.35)&(g>b*1.20)}
# Pixel anchors manually checked against original native raster tick marks.
panels={'ABS':dict(x0=139,x1=987,t1=2000,y0=761,y1=78,v1=3.5,
                   legend=(530,325,947,520)),
        'DES':dict(x0=156,x1=909,t1=2000,y0=1035,y1=1664,v1=-3.0,
                   legend=(566,1060,990,1230))}
samples=[]; omissions=[]
overlay=im.copy(); draw=ImageDraw.Draw(overlay)
for branch,p in panels.items():
    for code in ['F','R','G']:
        times=([20,35,50,70,100,150,200,300,400,500,650,800,1000,1200,1400,1500]
               if branch=='ABS' else
               [25,50,75,100,150,200,300,400,500,650,800,1000,1200,1500,1800,2000,2200])
        if branch=='ABS' and code=='R': times=[t for t in times if t<=1200]+[1250]
        if branch=='ABS' and code=='G': times+=[1700,1950]
        for t in times:
            x=int(round(p['x0']+t*(p['x1']-p['x0'])/p['t1']))
            ylo,yhi=(80,759) if branch=='ABS' else (1036,1715)
            yy,xx=np.where(masks[code][ylo:yhi,x:x+1]); yy=yy+ylo; xx=xx+x
            lx,ly,rx,ry=p['legend']
            keep=~((xx>=lx)&(xx<=rx)&(yy>=ly)&(yy<=ry))
            yy=yy[keep]; xx=xx[keep]
            if not len(yy):
                omissions.append(f'{branch} {code} {t} s: no separately visible colored stroke at selected column')
                continue
            y=float(np.median(yy)); px=float(np.median(xx))
            if max(yy)-min(yy)>95:
                raise ValueError(f'Multiple trace candidates: {branch} {code} {t}')
            ts=(px-p['x0'])*p['t1']/(p['x1']-p['x0'])
            value=(y-p['y0'])*p['v1']/(p['y1']-p['y0'])
            # Stroke extent and 2 px anchor/selection bound, deterministic envelopes, not SD.
            ybound=max(2.0,(max(yy)-min(yy))/2)+2
            samples.append(dict(dataset_id=f'P26-{code}-{branch}',code=code,branch=branch,
                                time_s=round(ts,5),value=round(value,7),pixel_x=px,pixel_y=y,
                                time_bound_s=round(4*p['t1']/(p['x1']-p['x0']),5),
                                value_bound=round(ybound*abs(p['v1']/(p['y1']-p['y0'])),7)))
            draw.ellipse((px-5,y-5,px+5,y+5),outline='black',width=2)
overlay.save(OUT/'P26_trace_overlay.png')
record=dict(source='S13',pdf_page=9,printed_page=3221,figure='12',
            source_image='performance-p9-image1.png',image_size=list(im.size),
            image_sha256=hashlib.sha256(args.image_path.read_bytes()).hexdigest(),
            calibration=panels,method='RGB stroke classification at selected pixel column; legend masked; median selected pixel; source overlay visually reviewed',
            uncertainty='Stroke envelope plus 2 px calibration/selection bound; time envelope 4 px. Not measurement uncertainty or independent replicates.',
            excluded='No artificial t=0 point. Ambiguous frame/zero intersections and final clipped endpoints omitted.',
            omissions=omissions,samples=samples)
(OUT/'P26_digitization.json').write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
print('Source trace samples:',len(samples))
