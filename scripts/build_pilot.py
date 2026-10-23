"""Build traceable 24-word pilot cells from visually checked page geometry."""
from pathlib import Path
import csv, json, io, math
import fitz, cv2, numpy as np
from PIL import Image, ImageDraw
from audit_sources import ROOT, DATA, DERIVED, write_csv, dump

# x boundaries at the first data line and at the final data line.
# y boundaries measured at image centre; refinement uses original grid pixels.
LAYOUT={
25: dict(words=['天','天空','天神'], x0=[275,449,675,894],x1=[239,418,650,873],ys=[205,244,287,328,370,409,449,490,532,573,614,654,695,736,777,818,860,901,942,984,1026,1068,1111,1152,1195,1237,1280,1323,1366]),
26: dict(words=['太阳','阳光','月亮','月晕'],x0=[69,292,526,744,974],x1=[61,291,523,728,992],ys=[204,245,286,327,367,408,449,490,530,571,613,653,694,735,777,818,858,901,943,985,1027,1070,1112,1154,1197,1240,1283,1327,1370]),
27: dict(words=['月食','日晕','日食'],x0=[235,448,654,876],x1=[220,435,651,873],ys=[208,248,289,331,371,412,453,494,535,576,617,658,699,740,781,822,863,904,945,986,1027,1068,1109,1151,1193,1236,1279,1322,1365]),
28: dict(words=['彩虹','星星','扫帚星','陨石'],x0=[74,294,525,721,973],x1=[49,279,518,717,973],ys=[205,246,285,327,367,408,449,489,530,571,612,653,694,734,775,818,859,901,943,985,1027,1070,1112,1155,1197,1240,1283,1327,1370]),
29: dict(words=['天河','雷','闪电'],x0=[268,472,647,886],x1=[250,454,644,867],ys=[217,258,301,342,384,426,465,509,548,589,630,671,712,753,794,835,876,917,958,999,1041,1084,1123,1163,1205,1247,1288,1331,1372]),
30: dict(words=['云','白云','乌云','风'],x0=[77,300,531,725,976],x1=[49,277,518,717,973],ys=[203,242,285,325,364,404,445,486,526,567,610,649,690,731,773,815,855,896,940,980,1024,1065,1110,1152,1195,1238,1281,1325,1368]),
31: dict(words=['雨','毛毛雨','暴雨'],x0=[293,454,683,916],x1=[272,437,664,891],ys=[209,248,289,332,371,412,453,494,534,577,617,659,698,741,781,822,862,903,946,987,1029,1071,1112,1154,1197,1239,1282,1325,1368])}

def run():
    with (DATA/'source_csv/词汇表.csv').open(encoding='utf-8-sig',newline='') as f:excel=list(csv.reader(f))
    wordrow={r[0]:i+1 for i,r in enumerate(excel) if i}
    from openpyxl.utils import get_column_letter
    doc=fitz.open(next(ROOT.glob('*.pdf'))); cells=[]; geometry=[]
    for n,g in LAYOUT.items():
        path=DERIVED/'pilot/pages'/f'p{n:04}.png';im=Image.open(io.BytesIO(path.read_bytes())).convert('RGB'); a=np.array(im.convert('L'));h,w=a.shape
        b=cv2.threshold(a,170,255,cv2.THRESH_BINARY_INV)[1]
        lines=cv2.HoughLinesP(b,1,np.pi/1800,threshold=40,minLineLength=w*.2,maxLineGap=30)
        candidates=[]
        for x1,y1,x2,y2 in lines[:,0]:
            if abs(y2-y1)<abs(x2-x1)*.07:
                slope=(y2-y1)/(x2-x1); candidates.append((slope*w/2+y1-slope*x1,slope,y1-slope*x1,abs(x2-x1)))
        boundaries=[]
        for y in g['ys']:
            ls=[v for v in candidates if abs(v[0]-y)<8]
            if ls:
                best=max(ls,key=lambda v:v[3]); boundaries.append([best[1],best[2]])
            else: boundaries.append([0,y])
        def xpos(k,y):
            frac=(y-g['ys'][0])/(g['ys'][-1]-g['ys'][0]);return g['x0'][k]+frac*(g['x1'][k]-g['x0'][k])
        overlay=im.copy();draw=ImageDraw.Draw(overlay)
        image_info=doc[n-1].get_image_info(xrefs=True)[0];ib=image_info['bbox']
        for r in range(28):
            for c,word in enumerate(g['words']):
                yy0=g['ys'][r];yy1=g['ys'][r+1];x0=xpos(c,(yy0+yy1)/2);x1=xpos(c+1,(yy0+yy1)/2)
                aa,bb=boundaries[r];cc,dd=boundaries[r+1]
                poly=[(x0,aa*x0+bb),(x1,aa*x1+bb),(x1,cc*x1+dd),(x0,cc*x0+dd)]
                box=[max(0,int(min(p[0] for p in poly))-2),max(0,int(min(p[1] for p in poly))-2),min(w,int(max(p[0] for p in poly))+3),min(h,int(max(p[1] for p in poly))+3)]
                record_id=f'yndy2016-p{n:04}-t01-r{r+1:02}-c{c+1:02}'
                cropdir=DERIVED/'pilot/crops';cropdir.mkdir(parents=True,exist_ok=True);crop=im.crop(box);crop.save(cropdir/f'{record_id}.png')
                # OCR copy is enlarged with unchanged grid; original crop above is retained.
                od=DERIVED/'pilot/ocr_input';od.mkdir(parents=True,exist_ok=True);crop.resize((crop.width*3,crop.height*3)).save(od/f'{record_id}.png')
                er=wordrow[word];coord=f'{get_column_letter(r+2)}{er}';raw=excel[er-1][r+1]
                pdfbox=[round(ib[0]+box[0]/w*(ib[2]-ib[0]),3),round(ib[1]+box[1]/h*(ib[3]-ib[1]),3),round(ib[0]+box[2]/w*(ib[2]-ib[0]),3),round(ib[1]+box[3]/h*(ib[3]-ib[1]),3)]
                cells.append(dict(record_id=record_id,pdf_page=n,printed_page=n-23,page_series='body',dialect_id=f'{r+1:02}',dialect_excel=excel[0][r+1],headword_raw=word,word_column=c+1,excel_sheet='词汇表',excel_cell=coord,excel_raw=raw,excel_provenance='human_entered_unverified',bbox_pdf=pdfbox,bbox_image=box,coordinate_system='PDF points top-left; original image pixels top-left',crop_path=(cropdir/f'{record_id}.png').relative_to(ROOT).as_posix(),ocr_raw=None,transcription_diplomatic=None,layout_status='pending_overlay_review',text_status='unreviewed',diacritic_status='unreviewed',tone_status='unreviewed',blank_status='unknown' if raw=='' else 'not_blank',reviewer=None,notes=[]))
                draw.line(poly+[poly[0]],fill='red',width=1);draw.text((int(x0+3),int(poly[0][1]+2)),f'{r+1:02}/{c+1}',fill='blue')
        overlay.save(DERIVED/'pilot'/f'grid-p{n:04}.png')
        geometry.append(dict(pdf_page=n,headwords=g['words'],boundaries=boundaries,x0=g['x0'],x1=g['x1'],method='agent measured template and Hough refinement; inspect overlay before acceptance'))
    assert len(cells)==672 and len({c['record_id'] for c in cells})==672
    for cell in cells:cell['book_entry_id']=f"{cell['printed_page']:03}-{cell['word_column']}"
    dest=DATA/'pilot';dest.mkdir(parents=True,exist_ok=True)
    (dest/'cells_initial.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in cells),encoding='utf-8')
    dump(dest/'geometry.json',geometry)
    print('Built',len(cells),'cells')

if __name__=='__main__':run()
