"""Documented plot transcription only; no fit or material model."""
from pathlib import Path
import json, math, hashlib, html, base64
import numpy as np
from PIL import Image, ImageDraw, ImageFont

import argparse
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--images-dir',type=Path,required=True)
parser.add_argument('--output-dir',type=Path,required=True)
args=parser.parse_args()
W=args.images_dir.resolve()
OUTPUT=args.output_dir.resolve()
if OUTPUT==W:raise ValueError('Use a separate scratch output directory')
OUTPUT.mkdir(parents=True,exist_ok=True)
datasets=[]
calibrations={}

def calibration(key,file,x0,x1,xv0,xv1,yticks,yvalues,log=False,coordinate_bound=40):
    coeff=np.polyfit(yticks,np.log10(yvalues) if log else yvalues,1)
    residual=max(abs(np.polyval(coeff,yticks)-(np.log10(yvalues) if log else yvalues)))
    c=dict(id=key,image=file,image_sha256=hashlib.sha256((W/file).read_bytes()).hexdigest(),
           image_size=list(Image.open(W/file).size),coordinate_system='native image pixels, origin top left',
           x_anchors=[[x0,xv0],[x1,xv1]],y_anchors=list(map(list,zip(yticks,yvalues))),
           y_type='log10' if log else 'linear',y_coeff=coeff.tolist(),
           max_y_anchor_residual=float(residual),coordinate_half_width_px=coordinate_bound,
           bound_basis='Conservative digitization envelope for glyph/stroke extent, manual trace selection, axis skew and calibration. Not a measured standard uncertainty or confidence interval.')
    calibrations[key]=c
    return c

ABS=calibration('H99-F4','huot-p4-image0.png',377.5,3224,0,2000,
                [55,461,867.5,1275.5,1683,2089,2496,2901.5,3310.5],list(range(8,-1,-1)))
DES=calibration('H99-F3','huot-p4-image1.png',409.5,3216,0,2000,
                [237.5,664,1093,1520.5,1949.5,2375.5,2804,3232],list(range(0,-8,-1)))
PCT=calibration('H99-F5','huot-p5-image1.png',467.5,3284.5,0,8,
                [48,310,754.5,2236,3271.5],[30,20,10,1,.2],True)
SAB=calibration('S11-F2','sabitu-p2-image1.png',80.5,655.5,0,50,[397.5,8.5],[0,1],coordinate_bound=4)

def xy(c,px,py):
    (x0,v0),(x1,v1)=c['x_anchors']
    x=v0+(px-x0)*(v1-v0)/(x1-x0)
    ly=float(np.polyval(c['y_coeff'],py))
    return float(x),float(10**ly if c['y_type']=='log10' else ly)

def point(c,px,py,method):
    x,y=xy(c,px,py)
    u=c['coordinate_half_width_px']
    xlo,_=xy(c,px-u,py);xhi,_=xy(c,px+u,py)
    _,ya=xy(c,px,py-u);_,yb=xy(c,px,py+u)
    return dict(pixel_x=round(px,3),pixel_y=round(py,3),x=x,y=y,
                bound_x=abs(xhi-xlo)/2,bound_y_low=min(ya,yb),bound_y_high=max(ya,yb),
                method=method,sample_kind='digitized_curve_trace_sample_not_original_laboratory_record')

def add_dataset(id,cal,specimen,branch,T,points,notes):
    datasets.append(dict(dataset_id=id,calibration=cal['id'],specimen_id=specimen,
                         branch=branch,T_K=T,points=points,notes=notes))

times=[50,100,200,300,400,600,800,1000,1200,1400,1600,1800,1950]
abs_guides={
 'H99-U-ABS-673':('H99-U',673,[1064.4,914.9,771.6,672.3,597,499.2,429.7,385.5,348,320.3,297.2,280.8,266.8]),
 'H99-U-ABS-573':('H99-U',573,[1340.6,1314.4,1278.5,1250.45,1211.3,1168.05,1122.4,1077,1044.3,1016.3,980.8,962.6,937.5]),
 'H99-U-ABS-423':('H99-U',423,[1423.7,1419.1,1420.9,1420,1415.1,1423,1416.4,1413.9,1422.1,1412.8,1412.1,1419.6,1416.4]),
 'H99-M20-ABS-573':('H99-M20',573,[None,None,385.5,282.4,227.3,194.65,180.1,169.15,166,169.05,161.85,158.9,156.15]),
 'H99-M20-ABS-473':('H99-M20',473,[1228.95,1166.6,1039.2,948.7,866.8,739.35,634.55,555.03,494.7,438.1,392.05,356.5,333.9]),
 'H99-M20-ABS-373':('H99-M20',373,[1365,1361.4,1350.1,1347.1,1337.2,1324.6,1302.7,1286.7,1272.4,1252.45,1236.6,1220.5,1209.7])}
for did,(spec,T,ys) in abs_guides.items():
    pts=[]
    for t,y in zip(times,ys):
        if y is None:continue
        px=377.5+(3224-377.5)*t/2000
        pts.append(point(ABS,px,y*3332/1504,'Manual selection of the correct raster-profile stroke/glyph centre; native coordinate restored from the documented 1504-pixel-wide inspection view'))
    if did=='H99-M20-ABS-573':
        for x,y in [(193,981),(212,775),(232,631),(253,531),(272,456)]:
            pts.append(point(ABS,x*3332/1504,y*3332/1504,'Manual selection of a visible early hollow-triangle centre in the inspection view'))
        pts.sort(key=lambda p:p['x'])
    add_dataset(did,ABS,spec,'absorption',T,pts,'Figure 4: caption filled=unmilled; hollow/plus=milled. Source pressure 1.0 MPa is retained as reported; absolute/gauge convention is unconfirmed. Initial nonzero content is preserved. wt% denominator and measurement uncertainty not stated. Trace samples are correlated and are not experimental replicates.')

des_guides={
 'H99-U-DES-648':('H99-U',648,[None,None,245.3,357.6,587.9,1038.5,1320.7,None,None,None,None,None,None]),
 'H99-U-DES-623':('H99-U',623,[None,None,None,None,129.1,158.6,None,358.5,486,644.8,808.9,944.5,1038.5]),
 'H99-U-DES-573':('H99-U',573,[None,None,None,None,111.85,119.55,109.8,91.4,108.2,112.5,99.4,120.5,128.45]),
 'H99-M20-DES-623':('H99-M20',623,[None,186.1,367.55,744.33,1000.07,1320.7,1376.65,None,None,None,None,None,None]),
 'H99-M20-DES-573':('H99-M20',573,[None,None,157.1,175.4,187.4,197.4,None,278.7,309.9,341.6,386.24,430.2,465.8])}
for did,(spec,T,ys) in des_guides.items():
    pts=[point(DES,409.5+(3216-409.5)*t/2000,y*3332/1512,'Manual raster-profile stroke/glyph-centre transcription; ambiguous overlaps omitted') for t,y in zip(times,ys) if y is not None]
    add_dataset(did,DES,spec,'desorption',T,pts,'Figure 3: filled=unmilled; hollow=milled. Source vertical axis is a signed change of hydrogen content, not remaining absolute hydrogen capacity. Caption pressure 0.015 MPa conflicts with prose 0.01 MPa; no unique operating pressure selected. Overlapping traces and late merged plateaus omitted; the visible unmilled 623 K curve is incomplete.')

pct_seeds={
 'H99-U-PCT-ABS':('H99-U','absorption',[(243,486),(662,491),(868,479),(976,468),(1053,455),(1100,441),(1130,428),(1167,414),(1193,400),(1217,388),(1257,361),(1280,347)]),
 'H99-U-PCT-DES':('H99-U','desorption',[(300,1007),(321,908),(343,810),(364,775),(388,744),(412,717),(437,691),(486,671),(561,654),(637,641),(1098,659),(1264,652),(1337,638)]),
 'H99-M20-PCT-ABS':('H99-M20','absorption',[(228,477),(1153,494),(1276,461),(1289,432),(1300,401),(1311,371),(1321,342)]),
 'H99-M20-PCT-DES':('H99-M20','desorption',[(240,1159),(241,1036),(241,909),(241,803),(244,732),(248,681),(252,654),(261,617),(290,585),(404,551),(777,534),(1336,550)])}
for did,(spec,branch,seeds) in pct_seeds.items():
    pts=[point(PCT,x*3332/1504,y*3332/1504,'Manual centre of a visibly resolved plotted marker; ambiguous left-edge and crowded high-capacity regions omitted') for x,y in seeds]
    add_dataset(did,PCT,spec,branch,623,pts,'Figure 5: filled=unmilled, open=milled; upper-pressure branch labelled absorption and lower branch desorption from curve continuity/Section 3.2, not explicit arrow labels. Sparse selected markers, not a complete laboratory dataset. Pressure axis is logarithmic in units of 0.1 MPa; convert displayed value x 100000 to reported Pa. Absolute/gauge convention and hold criterion not stated. Unmilled desorption explicitly not equilibrated. Listed image-reading order does not reconstruct the measurement sequence or hold history.')

rgb=np.array(Image.open(W/SAB['image']).convert('RGB')).astype(int)
r,g,b=rgb[:,:,0],rgb[:,:,1],rgb[:,:,2]
masks={
 'S11-PURE-DES':('S11-PURE',(b>70)&(r<100)&(g<70)&(b>r+35)),
 'S11-TiH2-DES':('S11-TiH2',(r>160)&(b>150)&(g<110)),
 'S11-Nb2O5-DES':('S11-Nb2O5',(r>130)&(g<100)&(b<100)&(r>g+50)),
 'S11-Mg2Ni-DES':('S11-Mg2Ni',(g>r+5)&(g>b+8)&(g<130)&(r<100))}
for did,(spec,mask) in masks.items():
    mask=mask.copy()
    mask[180:390,450:650]=False  # explicit legend exclusion, including cases where the plotted series is occluded
    pts=[]
    for t in [1,2,3,4,5,6,8,10,12,15,18,20,25,30,35,40,45,49]:
        px=80.5+575*t/50
        col=round(px)
        rows=np.flatnonzero(mask[7:399,col-1:col+2].any(axis=1))+7
        if len(rows)==0:continue
        segments=np.split(rows,np.where(np.diff(rows)>1)[0]+1)
        seg=segments[0]  # uppermost coloured segment: excludes matching legend below the actual curve
        py=float(np.median(seg))
        p=point(SAB,px,py,'Colour-mask assisted raster trace; uppermost series-colour segment at the selected time; legend excluded')
        # Values at the printed upper limit are plot-clipped; retain their finite extraction envelope.
        p['y']=min(1,max(0,p['y']))
        p['at_plot_limit']=py<=12
        pts.append(p)
    add_dataset(did,SAB,spec,'desorption',673.15,pts,'Figure 2: 400 degC, N=Pm/Pop=5. Pure-MgH2 control is not assigned Huot specimen history or assumed unmilled. Additive-labelled curves are separate source specimens. Source ordinate is reacted fraction; no absolute capacity inferred. min x 60 converts to seconds. Samples along a drawn curve are correlated, not independent raw measurements; points near one are limited by plot clipping.')

for d in datasets:
    for p in d['points']:
        if not all(math.isfinite(p[k]) for k in ['x','y','pixel_x','pixel_y']):raise ValueError('Nonfinite digitization')
    if d['calibration'] in ['H99-F3','H99-F4'] and any(p['x']<0 or p['x']>2000 for p in d['points']):raise ValueError('Bad time calibration')

result=dict(method='Source extraction and digitization only; all new data pending user approval',
            calibrations=calibrations,datasets=datasets,
            total_points=sum(len(d['points']) for d in datasets),
            assumptions='Digitization envelopes are proposed metadata, not physical measurement uncertainties. No capacity normalization, endpoint extrapolation, kinetic fit or material prediction performed.')
(OUTPUT/'digitized.json').write_text(json.dumps(result,indent=2),encoding='utf-8')

# Code-native SVG overlays preserve the original evidence bitmap unchanged.
colours=['#0066ff','#ff2200','#00aa44','#d000d0','#ff8800','#00aacc']
for cid,c in calibrations.items():
    width,height=c['image_size']
    buf=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" viewBox="0 0 '+str(width)+' '+str(height)+'">',
         '<image width="'+str(width)+'" height="'+str(height)+'" href="data:image/png;base64,'+base64.b64encode((W/c['image']).read_bytes()).decode()+'"/>']
    for j,d in enumerate([d for d in datasets if d['calibration']==cid]):
        for i,p in enumerate(d['points'],1):
            buf.append(f'<circle cx="{p["pixel_x"]}" cy="{p["pixel_y"]}" r="{12 if cid.startswith("H99") else 3}" fill="none" stroke="{colours[j%len(colours)]}" stroke-width="{5 if cid.startswith("H99") else 1.5}"><title>{html.escape(d["dataset_id"])} point {i}: {p["x"]:.5g}, {p["y"]:.5g}</title></circle>')
    buf.append('</svg>')
    (OUTPUT/(cid+'-overlay.svg')).write_text('\n'.join(buf),encoding='utf-8')

# Independent diagnostic charts on new canvases (not edits of source images).
font=ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf',22)
for cid,c in calibrations.items():
    canvas=Image.new('RGB',(1200,850),'white');draw=ImageDraw.Draw(canvas)
    draw.text((30,15),cid+' - pending digitized samples; no fit',fill='black',font=font)
    draw.rectangle((100,80,1120,700),outline='black',width=2)
    if cid=='H99-F4':xmin,xmax,ymin,ymax=0,2000,0,8
    elif cid=='H99-F3':xmin,xmax,ymin,ymax=0,2000,-7,.5
    elif cid=='H99-F5':xmin,xmax,ymin,ymax=0,8,math.log10(.2),math.log10(30)
    else:xmin,xmax,ymin,ymax=0,50,0,1
    for j,d in enumerate([d for d in datasets if d['calibration']==cid]):
        color=colours[j%len(colours)]
        draw.text((100+(j%3)*350,725+(j//3)*32),d['dataset_id'],fill=color,font=font)
        for p in d['points']:
            x=100+1020*(p['x']-xmin)/(xmax-xmin)
            y=700-620*((math.log10(p['y']) if cid=='H99-F5' else p['y'])-ymin)/(ymax-ymin)
            draw.ellipse((x-4,y-4,x+4,y+4),fill=color)
    canvas.save(OUTPUT/(cid+'-diagnostic.png'))
print(json.dumps({'datasets':len(datasets),'digitized_points':result['total_points'],
                  'per_figure':{cid:sum(len(d['points']) for d in datasets if d['calibration']==cid) for cid in calibrations},
                  'calibration_residuals':{cid:c['max_y_anchor_residual'] for cid,c in calibrations.items()}},indent=2))
