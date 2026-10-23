"""Read-only source audit; CSV uses UTF-8 BOM, original Unicode is untouched."""
from pathlib import Path
import csv, hashlib, json, io, sys
import fitz
import numpy as np
import cv2
from PIL import Image, ImageDraw
import openpyxl

ROOT = Path(__file__).absolute().parents[1]
DATA = ROOT / 'data'
DERIVED = ROOT / 'derived'

def write_csv(path, rows, fields=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('w', encoding='utf-8-sig', newline='') as f:
        if fields:
            w=csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)
        else:
            csv.writer(f, lineterminator='\n').writerows(rows)

def dump(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run():
    pdf=next(ROOT.glob('*.pdf')); xlsx=next(ROOT.glob('*.xlsx'))
    manifest={'source_id':'yndy2016','audit_date':'2026-10-23','sources':[
        {'file':p.name,'bytes':p.stat().st_size,'sha256':sha(p)} for p in (pdf,xlsx)]}
    wb=openpyxl.load_workbook(xlsx, data_only=False)
    sheetmeta=[]; cellmeta=[]
    for s in wb:
        rows=[[c.value if c.value is not None else '' for c in row] for row in s]
        dest=DATA/'source_csv'/f'{s.title}.csv'; write_csv(dest,rows)
        with dest.open(encoding='utf-8-sig',newline='') as f: back=list(csv.reader(f))
        assert back==[[str(v) for v in row] for row in rows]
        sheetmeta.append({'sheet':s.title,'rows':s.max_row,'columns':s.max_column,'csv':dest.relative_to(ROOT).as_posix(),'sha256':sha(dest),'nonempty':sum(c.value is not None for row in s for c in row)})
        for row in s:
            for c in row:
                if c.value is not None:
                    cellmeta.append({'sheet':s.title,'cell':c.coordinate,'data_type':c.data_type,'value':c.value})
    manifest['excel_sheets']=sheetmeta
    dump(DATA/'source_manifest.json',manifest)
    with (DATA/'excel_cells.jsonl').open('w',encoding='utf-8') as f:
        for r in cellmeta:f.write(json.dumps(r,ensure_ascii=False)+'\n')
    doc=fitz.open(pdf); pages=[]; thumbs=[]; footers=[]; seen={}; duplicates=[]
    for i,pg in enumerate(doc):
        n=i+1; infos=pg.get_image_info(xrefs=True)
        assert len(infos)==1,(n,len(infos))
        inf=infos[0]; pix=fitz.Pixmap(doc,inf['xref'])
        im=Image.frombytes('RGB' if pix.n==3 else 'L',(pix.width,pix.height),pix.samples).convert('RGB')
        grey=np.array(im.convert('L')); h,w=grey.shape
        digest=hashlib.sha256(pix.samples).hexdigest()
        if digest in seen:duplicates.append([seen[digest],n])
        seen[digest]=n
        inner=grey[int(h*.06):int(h*.90),int(w*.07):int(w*.94)]
        small=cv2.resize(inner,(256,384)); ink=float(np.mean(inner<150)); lap=float(cv2.Laplacian(small,cv2.CV_64F).var())
        bits=cv2.resize(grey,(9,8)); dhash=''.join('1' if v else '0' for v in (bits[:,1:]>bits[:,:-1]).ravel())
        if n<=7 or n==839:series='unpaged'; inferred=''; section='prelim' if n<8 else 'cover_back'; typ='prelim' if n<8 else 'cover'
        elif n<=23:series='front';inferred=n-7;section='phonology';typ='table'
        elif n<=831:series='body';inferred=n-23;section='upper' if n<400 else 'lower';typ='table'
        else:series='appendix';inferred=n-23;section='appendix';typ='prose'
        if n in [7,14,833]:typ='near_blank_candidate'
        if n in [24,400,832]:typ='divider'
        if n==8:typ='dialect_list'
        flags=[]
        if ink<.015:flags.append('low_ink_candidate')
        if lap<100:flags.append('low_detail_candidate')
        pages.append(dict(source_id='yndy2016',pdf_page=n,page_label_raw='',printed_page='',printed_page_inferred=inferred,page_series=series,section=section,page_type=typ,width=pg.rect.width,height=pg.rect.height,rotation=pg.rotation,image_width=w,image_height=h,image_count=len(infos),image_bbox=json.dumps(inf['bbox']),effective_dpi_x=round(w/(inf['bbox'][2]-inf['bbox'][0])*72,2),effective_dpi_y=round(h/(inf['bbox'][3]-inf['bbox'][1])*72,2),quality_flags=';'.join(flags),mapping_status='pending_footer_review',visual_quality_status='pending_contact_review',ink_fraction=round(ink,5),laplacian_256=round(lap,2),pixel_sha256=digest,dhash=dhash,notes='Numeric image metrics are screening only; not IPA readability certification.'))
        t=Image.new('RGB',(210,310),'white');v=im.copy();v.thumbnail((200,280));t.paste(v,((210-v.width)//2,25));ImageDraw.Draw(t).text((6,5),f'PDF {n:04}',fill='black');thumbs.append(t)
        crop=im.crop((int(w*.25),int(h*.905),int(w*.75),h));crop.thumbnail((145,65));t=Image.new('RGB',(150,90),'white');t.paste(crop,((150-crop.width)//2,20));ImageDraw.Draw(t).text((3,2),f'{n:04}',fill='black');footers.append(t)
        if 25<=n<=31 or n in [9,15,23]:
            dest=DERIVED/'pilot'/'pages'/f'p{n:04}.png';dest.parent.mkdir(parents=True,exist_ok=True);im.save(dest)
        if n%100==0:print('audited',n,flush=True)
    write_csv(DATA/'pages_initial.csv',pages,list(pages[0]))
    for items,size,cols,batch,folder in [(thumbs,(210,310),7,42,'contacts'),(footers,(150,90),10,100,'footers')]:
        dest=DERIVED/'audit'/folder;dest.mkdir(parents=True,exist_ok=True)
        for start in range(0,len(items),batch):
            chunk=items[start:start+batch];sheet=Image.new('RGB',(size[0]*cols,size[1]*((len(chunk)+cols-1)//cols)),'#bbb')
            for j,t in enumerate(chunk):sheet.paste(t,((j%cols)*size[0],(j//cols)*size[1]))
            sheet.save(dest/f'{start+1:04}-{start+len(chunk):04}.jpg',quality=90)
    dump(DATA/'image_screening.json',{'page_count':len(pages),'exact_pixel_duplicates':duplicates,'min_image_width':min(r['image_width'] for r in pages),'max_image_width':max(r['image_width'] for r in pages),'image_heights':sorted(set(r['image_height'] for r in pages)),'metrics_warning':'Screening metrics do not certify legibility; page labels and quality require visual review.'})
    print(json.dumps({'pages':len(pages),'duplicates':duplicates,'sheets':sheetmeta},ensure_ascii=False),flush=True)

if __name__=='__main__':run()
