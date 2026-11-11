"""Deterministic edge-grid crop experiment; never read reference transcriptions."""
import hashlib
import json
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageOps

ROOT=Path(__file__).absolute().parents[1]
folder=ROOT/'data/local_ocr_benchmarks/calamari-20261109'
parser=argparse.ArgumentParser();parser.add_argument('--slanted',action='store_true');parser.add_argument('--long-lines',action='store_true');parser.add_argument('--binary',action='store_true');args=parser.parse_args()
if args.binary:args.long_lines=True
variant='binary' if args.binary else 'grid-long' if args.long_lines else 'grid' if args.slanted else 'interior'
selection=json.loads((folder/'selection.json').read_text(encoding='utf-8'))
out=folder/variant;out.mkdir(exist_ok=False)
derived=[];history=[]
for s in selection:
    image=Image.open(s['image']).convert('RGB');a=np.array(image.convert('L'));h,w=a.shape
    threshold=None
    if args.binary:
        import cv2
        threshold,a=cv2.threshold(a,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
        image=Image.fromarray(a)
    dark=a<160
    horizontal=np.flatnonzero(dark.mean(axis=1)>.65)
    vertical=np.flatnonzero(dark.mean(axis=0)>.65)
    top=[int(y) for y in horizontal if y<h*.2];bottom=[int(y) for y in horizontal if y>h*.8]
    left=[int(x) for x in vertical if x<w*.15];right=[int(x) for x in vertical if x>w*.85]
    box=[max(left)+2 if left else 0,max(top)+2 if top else 0,min(right)-1 if right else w,min(bottom)-1 if bottom else h]
    if args.slanted or args.long_lines:
        import cv2
        lines=cv2.HoughLinesP((dark*255).astype('uint8'),1,np.pi/180,threshold=max(12,int(min(w,h)*.4)),minLineLength=max(15,int(min(w,h)*.5)),maxLineGap=8)
        if args.long_lines:
            horizontal=cv2.HoughLinesP((dark*255).astype('uint8'),1,np.pi/180,threshold=20,minLineLength=max(15,int(w*.6)),maxLineGap=8)
            vertical=cv2.HoughLinesP((dark*255).astype('uint8'),1,np.pi/180,threshold=12,minLineLength=max(15,int(h*.6)),maxLineGap=4)
            present=[x for x in [horizontal,vertical] if x is not None]
            lines=np.concatenate(present) if present else None
        if lines is not None:
            for x1,y1,x2,y2 in lines[:,0]:
                if abs(x2-x1)>w*.6 and abs(y2-y1)<w*.12:
                    if max(y1,y2)<h*.25:box[1]=max(box[1],int(max(y1,y2))+3)
                    if min(y1,y2)>h*.75:box[3]=min(box[3],int(min(y1,y2))-2)
                if abs(y2-y1)>h*.6 and abs(x2-x1)<h*.12:
                    if max(x1,x2)<w*.15:box[0]=max(box[0],int(max(x1,x2))+3)
                    if min(x1,x2)>w*.85:box[2]=min(box[2],int(min(x1,x2))-2)
    if box[2]<=box[0] or box[3]<=box[1]:raise ValueError('invalid crop')
    crop=ImageOps.expand(image.crop(tuple(box)),border=8,fill='white')
    path=out/(s['record_id']+'.png');crop.save(path)
    derived.append(dict(record_id=s['record_id'],image=str(path),image_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    history.append(dict(record_id=s['record_id'],source_image=s['image'],source_sha256=s['image_sha256'],source_crop_bbox=box,white_padding=8,otsu_threshold=threshold,image=str(path),image_sha256=derived[-1]['image_sha256']))
(folder/(variant+'-selection.json')).write_text(json.dumps(derived,ensure_ascii=False,indent=2),encoding='utf-8')
(folder/(variant+'-transformations.json')).write_text(json.dumps(dict(policy='dark<160; edge row/column occupancy>.65; edge-only crop plus 8px white padding; optional Hough slanted edge lines; no gold use',slanted=args.slanted,script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),records=history),ensure_ascii=False,indent=2),encoding='utf-8')
print('Prepared',len(derived),'derived crops; original pixels unchanged inside crop')
