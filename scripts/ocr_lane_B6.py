# coding: utf-8
"""Generic grid detection with per-page headword metadata; never fills equal row bins."""
import argparse, json, csv, hashlib
from pathlib import Path
import cv2, fitz, numpy as np
from PIL import Image, ImageDraw
from audit_sources import ROOT, DATA, DERIVED, write_csv, dump

def peaks(hist, threshold, gap=8):
    groups=[]
    for x in np.where(hist>threshold)[0]:
        if not groups or x-groups[-1][-1]>gap:groups.append([int(x)])
        else:groups[-1].append(int(x))
    return [int(round(np.average(v,weights=hist[v]))) for v in groups]

def detect_grid(grey, expected_columns):
    b=cv2.adaptiveThreshold(grey,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY_INV,31,12)
    hm=cv2.morphologyEx(cv2.dilate(b,np.ones((3,1),np.uint8)),cv2.MORPH_OPEN,np.ones((1,65),np.uint8))
    vm=cv2.morphologyEx(cv2.dilate(b,np.ones((1,3),np.uint8)),cv2.MORPH_OPEN,np.ones((35,1),np.uint8))
    grid=cv2.morphologyEx(hm|vm,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
    contours,_=cv2.findContours(grid,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    hull=cv2.convexHull(max(contours,key=cv2.contourArea))
    quad=cv2.approxPolyDP(hull,.02*cv2.arcLength(hull,True),True).reshape(-1,2).astype('float32')
    if len(quad)!=4:raise ValueError(f'表格外框不是四角：{len(quad)}，需要布局复核')
    quad=quad[np.argsort(quad[:,1])]
    quad=np.array([quad[:2][np.argmin(quad[:2,0])],quad[:2][np.argmax(quad[:2,0])],quad[2:][np.argmax(quad[2:,0])],quad[2:][np.argmin(quad[2:,0])]])
    W,H=1000,1400
    matrix=cv2.getPerspectiveTransform(quad,np.float32([[0,0],[W-1,0],[W-1,H-1],[0,H-1]]))
    rect=cv2.warpPerspective(b,matrix,(W,H))
    hm=cv2.morphologyEx(cv2.dilate(rect,np.ones((3,1),np.uint8)),cv2.MORPH_OPEN,np.ones((1,90),np.uint8))
    vm=cv2.morphologyEx(cv2.dilate(rect,np.ones((1,3),np.uint8)),cv2.MORPH_OPEN,np.ones((70,1),np.uint8))
    ys=peaks((hm>0).sum(axis=1),W*.35);xs=peaks((vm>0).sum(axis=0),H*.35)
    if len(ys)!=30:
        ys=peaks((hm>0).sum(axis=1),W*.25)
    if len(ys)==29 and ys[-1]<H-20:
        edge=[y for y in peaks((hm>0).sum(axis=1),W*.05) if y>H-20]
        if len(edge)==1: ys.append(edge[0])
    if len(xs)!=expected_columns+1:
        # Curved/weak outer line: retain only actually detected long-line peaks.
        xs=peaks((vm>0).sum(axis=0),H*.25)
    if len(ys)!=30 or len(xs)!=expected_columns+1:
        raise ValueError(f'检测边界数异常：横{len(ys)}纵{len(xs)}，预期30/{expected_columns+1}；禁止等分填格')
    rowheights=np.diff(ys[1:])
    if min(rowheights)<.65*np.median(rowheights) or max(rowheights)>1.4*np.median(rowheights):
        raise ValueError('数据行高异常，需检查跨行/漏线')
    return dict(quad=quad.tolist(),matrix=matrix.tolist(),inverse=np.linalg.inv(matrix).tolist(),xs=xs,ys=ys,rectified_size=[W,H])

def run_grid():
    args=LANE_ARGS
    metas=json.loads(args.metadata.read_text(encoding='utf-8'))
    sources=json.loads((DATA/'source_manifest.json').read_text(encoding='utf-8'))['sources']
    pdf_sources=[s for s in sources if s['file'].lower().endswith('.pdf')]
    if len(pdf_sources)!=1:raise ValueError('需明确唯一PDF来源，不能从目录任取PDF')
    pdf_source=pdf_sources[0];pdf_path=ROOT/pdf_source['file']
    if hashlib.sha256(pdf_path.read_bytes()).hexdigest()!=pdf_source['sha256']:raise ValueError('PDF来源哈希已改变，先重新建档')
    doc=fitz.open(pdf_path)
    allcells=[]
    for meta in metas:
        n=meta['pdf_page'];folder=DERIVED/'ocr'/f'p{n:04}';folder.mkdir(parents=True,exist_ok=True)
        info=doc[n-1].get_image_info(xrefs=True)[0];pix=fitz.Pixmap(doc,info['xref']);pix.save(str(folder/'source.png'))
        im=Image.frombytes('RGB' if pix.n==3 else 'L',(pix.width,pix.height),pix.samples).convert('RGB');grey=np.array(im.convert('L'))
        layout=detect_grid(grey,len(meta['words'])+int(meta['has_dialect_labels']))
        existing_manifest=DATA/f'ocr/pages/p{n:04}/manifest.json'
        if existing_manifest.exists():
            previous=json.loads(existing_manifest.read_text(encoding='utf-8'))
            if previous.get('stage')=='agent_reviewed_with_open_issues':
                if previous['layout']!=layout or any(previous.get(k)!=meta.get(k) for k in meta):
                    raise ValueError('已核页面的布局或词目关联已变化；在写切片前停止，需独立布局修订')
        inverse=np.array(layout['inverse']);xs,ys=layout['xs'],layout['ys'];offset=int(meta['has_dialect_labels'])
        drawim=im.copy();draw=ImageDraw.Draw(drawim);pagecells=[]
        for r in range(28):
            for c,word in enumerate(meta['words']):
                corners=np.float32([[[xs[c+offset],ys[r+1]],[xs[c+offset+1],ys[r+1]],[xs[c+offset+1],ys[r+2]],[xs[c+offset],ys[r+2]]]])
                poly=cv2.perspectiveTransform(corners,inverse)[0];polylist=[[round(float(x),3),round(float(y),3)] for x,y in poly]
                box=[max(0,int(poly[:,0].min())-3),max(0,int(poly[:,1].min())-3),min(pix.width,int(poly[:,0].max())+4),min(pix.height,int(poly[:,1].max())+4)]
                extra=meta.get('crop_padding_overrides',{}).get(f'r{r+1:02}-c{c+1:02}',{})
                box[0]=max(0,box[0]-extra.get('left',0));box[2]=min(pix.width,box[2]+extra.get('right',0))
                rid=f'yndy2016-p{n:04}-t01-r{r+1:02}-c{c+1:02}';cropfolder=folder/'crops';cropfolder.mkdir(exist_ok=True);crop=im.crop(box);crop.save(cropfolder/f'{rid}.png')
                infolder=DERIVED/f'ocr/{LANE_ARGS.batch}_inputs';infolder.mkdir(exist_ok=True,parents=True);crop.resize((crop.width*3,crop.height*3)).save(infolder/f'{rid}.png')
                ib=info['bbox'];pdfbox=[round(ib[0]+box[0]/pix.width*(ib[2]-ib[0]),3),round(ib[1]+box[1]/pix.height*(ib[3]-ib[1]),3),round(ib[0]+box[2]/pix.width*(ib[2]-ib[0]),3),round(ib[1]+box[3]/pix.height*(ib[3]-ib[1]),3)]
                record=dict(record_id=rid,book_entry_id=f"{meta['printed_page']:03}-{c+1}",pdf_page=n,printed_page=meta['printed_page'],page_series='body',headword_raw=word,word_column=c+1,dialect_id=f'{r+1:02}',bbox_pdf=pdfbox,bbox_image=box,polygon_image=polylist,image_size=[pix.width,pix.height],crop_path=(cropfolder/f'{rid}.png').relative_to(ROOT).as_posix(),page_image=(folder/'source.png').relative_to(ROOT).as_posix(),layout_status='pending_overlay_review',text_status='unreviewed',diacritic_status='unreviewed',tone_status='unreviewed',blank_status='unknown',agent_candidate=None,transcription_diplomatic=None,ocr_raw_by_method={},issues=[])
                pagecells.append(record);allcells.append(record)
                draw.line([tuple(p) for p in polylist]+[tuple(polylist[0])],fill='red',width=1);draw.text(tuple(poly[0]+[3,2]),f'{r+1:02}/{c+1}',fill='blue')
        drawim.save(folder/'overlay.png')
        # Seven-row sheets support a second visual reading at twice the source pixel size.
        for start in range(1,29,7):
            width,height=620,150;sheet=Image.new('RGB',(len(meta['words'])*width,7*height),'#eeeeee');sd=ImageDraw.Draw(sheet)
            for record in pagecells:
                row=int(record['dialect_id'])
                if not start<=row<start+7:continue
                crop=im.crop(record['bbox_image']);crop=crop.resize((crop.width*2,crop.height*2))
                x=(record['word_column']-1)*width;y=(row-start)*height
                sheet.paste(crop,(x,y+20));sd.text((x+5,y+3),f"p{n} r{row:02} c{record['word_column']}",fill='black')
            sheet.save(folder/f'review-{start:02}.png')
        dfolder=DATA/'ocr/pages'/f'p{n:04}';dfolder.mkdir(parents=True,exist_ok=True)
        (dfolder/'cells_initial.jsonl').write_text(''.join(json.dumps(c,ensure_ascii=False)+'\n' for c in pagecells),encoding='utf-8')
        write_csv(dfolder/'headwords.csv',[dict(book_entry_id=f"{meta['printed_page']:03}-{i+1}",headword_raw=w,word_column=i+1) for i,w in enumerate(meta['words'])],['book_entry_id','headword_raw','word_column'])
        # Rerendering crops must not replace the later reviewed manifest/statuses.
        manifest_path=dfolder/'manifest.json'
        initial=dict(**meta,layout=layout,stage='layout_detected_pending_visual_check',cell_count=len(pagecells),source_image_sha256=hashlib.sha256((folder/'source.png').read_bytes()).hexdigest(),source_pdf_sha256=pdf_source['sha256'])
        if manifest_path.exists():
            previous=json.loads(manifest_path.read_text(encoding='utf-8'))
            if previous.get('stage')=='agent_reviewed_with_open_issues':
                if previous['layout']!=layout or previous['source_image_sha256']!=initial['source_image_sha256']:
                    raise ValueError('检测布局或来源变化，需独立布局修订，不能覆盖已核manifest')
                initial.update(previous)
        dump(manifest_path,initial)
        print(n,len(pagecells),flush=True)
    assert len({r['record_id'] for r in allcells})==len(allcells)



def validate_batch(batch, metas):
    import io, unicodedata
    from finalize_ocr_batch import read_jsonl
    allrows=[]; revisions=[]
    for meta in metas:
        page=meta['pdf_page'];cols=len(meta['words']);folder=DATA/f'ocr/pages/p{page:04}'
        rows=read_jsonl(folder/'cells.jsonl');manifest=json.loads((folder/'manifest.json').read_text(encoding='utf-8'))
        assert len(rows)==28*cols==manifest['cell_count']
        assert len(manifest['layout']['ys'])==30 and len(manifest['layout']['xs'])==cols+int(meta['has_dialect_labels'])+1
        assert {(int(r['dialect_id']),r['word_column']) for r in rows}=={(r,c) for r in range(1,29) for c in range(1,cols+1)}
        for r in rows:
            assert r['book_entry_id']==f"{meta['printed_page']:03}-{r['word_column']}"
            l,t,rr,b=r['bbox_image'];W,H=r['image_size'];assert 0<=l<rr<=W and 0<=t<b<=H
            assert len(r['polygon_image'])==4 and all(l<=x<rr and t<=y<b for x,y in r['polygon_image'])
            im=Image.open(io.BytesIO((ROOT/r['crop_path']).read_bytes()));assert im.size==(rr-l,b-t)
            assert (ROOT/r['page_image']).is_file() and (ROOT/r['comparison_sheet']).is_file()
            assert r['blank_status']==('not_blank' if r['agent_candidate'] else 'source_blank_agent_checked')
            assert r['ocr_evidence']['status']=='not_run' and r['reviewer'].startswith('agent:')
            assert r['layout_status']=='verified'
            assert r['tone_status']=='not_applicable' if not any(ch in '⁰¹²³⁴⁵⁶⁷⁸⁹' for ch in r['agent_candidate']) else r['tone_status'] in ['verified','needs_review']
        assert len(read_jsonl(folder/'reviews.jsonl'))==len(rows)
        allrows+=rows;revisions+=read_jsonl(folder/'revisions.jsonl')
    with (DATA/f'ocr/{batch}_visual_readings.tsv').open(encoding='utf-8',newline='') as stream:raw=list(csv.DictReader(stream,delimiter='\t'))
    initial={(int(r['pdf_page']),int(r['dialect_id'])):r for r in raw}
    assert len(initial)==28*len(metas)
    assert len(allrows)==len({r['record_id'] for r in allrows})
    for r in allrows:assert r['ocr_raw_by_method']['agent_visual_initial']==initial[(r['pdf_page'],int(r['dialect_id']))][f"c{r['word_column']}"]
    mapping={r['record_id']:r for r in allrows}
    for rev in revisions:
        r=mapping[rev['record_id']];assert rev['old_value']==r['ocr_raw_by_method']['agent_visual_initial'] and rev['new_value']==r['agent_candidate'] and rev['new_value']!=rev['old_value']
    for export in (DATA/'ocr/exports').glob(f'batch-{batch}*.csv'):
        assert export.read_bytes().startswith(b'\xef\xbb\xbf')
        with export.open(encoding='utf-8-sig',newline='') as stream:assert len(list(csv.DictReader(stream))) in [len(allrows),sum(len(m['words']) for m in metas)]
    result=dict(result='passed',batch=batch,pages=[m['pdf_page'] for m in metas],cells=len(allrows),unique_ids=len(mapping),crop_dimensions_checked=len(allrows),polygon_bounds_checked=len(allrows),raw_initial_roundtrip=len(allrows),reviews=len(allrows),revisions=len(revisions),source_blank=sum(not r['agent_candidate'] for r in allrows),tone_verified=sum(r['tone_status']=='verified' for r in allrows),tone_needs_review=sum(r['tone_status']=='needs_review' for r in allrows),diacritic_needs_review=sum(r['diacritic_status']=='needs_review' for r in allrows),explicit_combining_cells=sum(any(unicodedata.combining(c) for c in r['agent_candidate']) for r in allrows),unknown_glyph_cells=sum('[?]' in r['agent_candidate'] for r in allrows),windows_ocr='not_run',human_verified=0,export_encoding='UTF-8 BOM')
    target=ROOT/f'reports/ocr/{batch}-validation.json';target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,ensure_ascii=False))

if __name__=='__main__':
    ap=argparse.ArgumentParser(); ap.add_argument('--batch',required=True); ap.add_argument('--metadata',type=Path); ap.add_argument('--finalize',action='store_true'); ap.add_argument('--validate',action='store_true'); LANE_ARGS=ap.parse_args()
    if LANE_ARGS.metadata is None: LANE_ARGS.metadata=DATA/f'ocr/{LANE_ARGS.batch}_headwords.json'
    import re
    if not re.fullmatch(r'C[0-9]{3}_[0-9]{3}',LANE_ARGS.batch): raise ValueError('Lane B only accepts an explicitly assigned Cnnn_nnn batch')
    preflight=json.loads(LANE_ARGS.metadata.read_text(encoding='utf-8'))
    for meta in preflight:
        target=DATA/f'ocr/pages/p{meta["pdf_page"]:04}/manifest.json'
        if not LANE_ARGS.validate and target.exists() and json.loads(target.read_text(encoding='utf-8')).get('stage')=='agent_reviewed_with_open_issues':
            raise ValueError(f'Reviewed page already exists; no automatic overwrite: {target}')
    if LANE_ARGS.validate: validate_batch(LANE_ARGS.batch,preflight)
    elif not LANE_ARGS.finalize: run_grid()
    else:
        source=(ROOT/'scripts/finalize_ocr_batch.py').read_text(encoding='utf-8')
        source=source.replace('marks = [c for c in value if unicodedata.combining(c)]',"marks = [c for c in unicodedata.normalize('NFD',''.join(ch for ch in value if ch not in 'ç')) if unicodedata.combining(c)]")
        metas=json.loads(LANE_ARGS.metadata.read_text(encoding='utf-8'))
        pages=[m['pdf_page'] for m in metas]; cells_n=sum(28*len(m['words']) for m in metas); rows_n=28*len(metas); words_n=sum(len(m['words']) for m in metas)
        source=source.replace('B001',LANE_ARGS.batch).replace('== 112',f'== {rows_n}').replace('== 392',f'== {cells_n}').replace('cells=392, words=14',f'cells={cells_n}, words={words_n}').replace('for page in range(32, 36):',f'for page in {pages!r}:')
        old="local = {Path(r['image']).stem: r for r in read_jsonl(DATA / 'ocr/"+LANE_ARGS.batch+"_windows_ocr.jsonl')}"
        pagecols=[(m['pdf_page'],len(m['words'])) for m in metas]
        new="local = {f'yndy2016-p{p:04}-t01-r{r:02}-c{c:02}': {'text':'','status':'not_run','reason':'Independent Windows OCR not run; empty value is not evidence for source blank.'} for p,cols in "+repr(pagecols)+" for r in range(1,29) for c in range(1,cols+1)}"
        source=source.replace(old,new)
        source=source.replace("            reviews.append({k: r[k]", "            if any(i['code']=='SOURCE_OVERARC' for i in issues):\n                r['diacritic_status']='needs_review'\n                r['source_annotations']=[dict(type='over_arc',location='above source syllables; exact scope unresolved',encoding_status='needs_review',note='Presence visually checked; exact scope/function/Unicode unresolved.')]\n            reviews.append({k: r[k]")
        source=source.replace("tone_status='verified' if value else 'not_applicable'", "tone_status=('needs_review' if r['record_id'] in decisions.get('tone_needs_review',[]) else 'verified') if TONES.findall(value) else 'not_applicable'")
        exec(compile(source,str(ROOT/'scripts/finalize_ocr_batch.py'),'exec'),{'__name__':'__main__','__file__':str(ROOT/'scripts/finalize_ocr_batch.py')})
