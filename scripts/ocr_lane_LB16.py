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

def detect_grid(grey, expected_columns, manual_quad=None):
    b=cv2.adaptiveThreshold(grey,255,cv2.ADAPTIVE_THRESH_GAUSSIAN_C,cv2.THRESH_BINARY_INV,31,12)
    hm=cv2.morphologyEx(cv2.dilate(b,np.ones((3,1),np.uint8)),cv2.MORPH_OPEN,np.ones((1,65),np.uint8))
    vm=cv2.morphologyEx(cv2.dilate(b,np.ones((1,3),np.uint8)),cv2.MORPH_OPEN,np.ones((35,1),np.uint8))
    grid=cv2.morphologyEx(hm|vm,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8))
    contours,_=cv2.findContours(grid,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    hull=cv2.convexHull(max(contours,key=cv2.contourArea))
    quad=cv2.approxPolyDP(hull,.02*cv2.arcLength(hull,True),True).reshape(-1,2).astype('float32')
    if len(quad)!=4 and manual_quad is not None: quad=np.array(manual_quad,dtype='float32')
    if len(quad)!=4:raise ValueError(f'表格外框不是四角：{len(quad)}，需要布局复核')
    quad=quad[np.argsort(quad[:,1])]
    quad=np.array([quad[:2][np.argmin(quad[:2,0])],quad[:2][np.argmax(quad[:2,0])],quad[2:][np.argmax(quad[2:,0])],quad[2:][np.argmin(quad[2:,0])]])
    if manual_quad is not None:quad=np.array(manual_quad,dtype="float32")
    W,H=1000,1400
    matrix=cv2.getPerspectiveTransform(quad,np.float32([[0,0],[W-1,0],[W-1,H-1],[0,H-1]]))
    rect=cv2.warpPerspective(b,matrix,(W,H))
    hm=cv2.morphologyEx(cv2.dilate(rect,np.ones((3,1),np.uint8)),cv2.MORPH_OPEN,np.ones((1,90),np.uint8))
    vm=cv2.morphologyEx(cv2.dilate(rect,np.ones((1,3),np.uint8)),cv2.MORPH_OPEN,np.ones((70,1),np.uint8))
    ys=peaks((hm>0).sum(axis=1),W*.18);xs=peaks((vm>0).sum(axis=0),H*.20)
    print(quad.tolist(),ys,xs,flush=True)
    if len(xs)==4 and expected_columns==4 and xs[0]>200: xs=[1]+xs # Actual faint source outer left edge, checked on PDF740.
    if len(ys)!=30 or len(xs)!=expected_columns+1:
        raise ValueError(f'检测边界数异常：横{len(ys)}纵{len(xs)}，预期30/{expected_columns+1}；禁止等分填格')
    rowheights=np.diff(ys[1:])
    if min(rowheights)<.65*np.median(rowheights) or max(rowheights)>1.4*np.median(rowheights):
        raise ValueError('数据行高异常，需检查跨行/漏线')
    return dict(quad=quad.tolist(),matrix=matrix.tolist(),inverse=np.linalg.inv(matrix).tolist(),xs=xs,ys=ys,rectified_size=[W,H])

def run():
    ap=argparse.ArgumentParser();ap.add_argument('--batch',required=True);ap.add_argument('--metadata',type=Path,default=DATA/'ocr/B002A_headwords.json');args=ap.parse_args()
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
        layout=detect_grid(grey,len(meta['words'])+int(meta['has_dialect_labels']),meta.get('manual_quad'))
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
                rid=f'yndy2016-p{n:04}-t01-r{r+1:02}-c{c+1:02}';cropfolder=folder/'crops';cropfolder.mkdir(exist_ok=True);crop=im.crop(box);crop.save(cropfolder/f'{rid}.png')
                infolder=DERIVED/('ocr/'+args.batch+'_inputs');infolder.mkdir(exist_ok=True,parents=True);crop.resize((crop.width*3,crop.height*3)).save(infolder/f'{rid}.png')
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

if __name__=='__main__':run()
