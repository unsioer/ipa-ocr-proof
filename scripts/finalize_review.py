"""Apply explicit agent review decisions; retain raw Excel and OCR separately."""
import csv, json, re, hashlib, unicodedata, html, collections
from pathlib import Path
from audit_sources import ROOT, DATA, DERIVED, write_csv, dump, sha
from update_working_csv import normalize_aspiration

DATE='2026-10-23'
def loadlines(path):return [json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip()]
def savelines(path, rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')

def main():
    initial=DATA/'pages_initial.csv'
    if not initial.exists():
        # One-time migration from the initial audit produced before review.
        initial.write_bytes((DATA/'pages.csv').read_bytes())
    pages=list(csv.DictReader(initial.open(encoding='utf-8-sig',newline='')))
    unnumbered={1,2,3,4,5,6,7,14,24,400,832,833,839}
    special={1:'cover',2:'title',3:'copyright',4:'preface',5:'publication_note',6:'contents',7:'near_blank',8:'dialect_list',14:'near_blank',24:'divider',400:'divider',832:'divider',833:'near_blank',839:'cover'}
    for r in pages:
        n=int(r['pdf_page'])
        r['printed_page']='' if n in unnumbered else r['printed_page_inferred']
        r['page_label_raw']=r['printed_page']
        r['mapping_status']='no_visible_number' if n in unnumbered else 'agent_footer_checked'
        r['visual_quality_status']='agent_contact_screened_not_glyph_certified'
        if n in special:r['page_type']=special[n]
        r['contact_sheet']=f'derived/audit/contacts/{((n-1)//42)*42+1:04}-{min(839,((n-1)//42+1)*42):04}.jpg'
        r['footer_sheet']=f'derived/audit/footers/{((n-1)//100)*100+1:04}-{min(839,((n-1)//100+1)*100):04}.jpg'
        r['reviewer']='agent:Codex';r['review_date']=DATE
        r['quality_flags']=';'.join(filter(None,[r['quality_flags'],'faint_diacritic_risk_150dpi' if 9<=n<=831 and n not in [14,24,400] else '']))
        r['notes']='全页缩略图版式筛查及页脚逐页检查；不是全文逐字清晰度认证。'
        if n in [7,14,833]:r['notes']+=' 近空白页有透印，不作缺页删除；该页未见印刷页码。'
        if n in [24,400,832]:r['notes']+=' 分隔页未见页脚数字；印刷页推算值仅占位。'
        if n==2:r['quality_flags']+=';black_border;perspective'
        if n in [13,337,338,346]:r['quality_flags']+=';local_detail_review_recommended';r['notes']+=' 缩略图见列线倾斜或局部字迹偏淡，进入本页OCR前查原像素。'
    write_csv(DATA/'pages.csv',pages,list(pages[0]))
    dump(DATA/'audit_visual_review.json',dict(reviewer='agent:Codex',date=DATE,contact_pages_reviewed=list(range(1,840)),footer_pages_reviewed=list(range(1,840)),visible_numeric_labels=839-len(unnumbered),no_visible_number=sorted(unnumbered),scope='All 20 contact sheets and 9 footer sheets viewed; coarse full-page audit, not a 839-page glyph-level legibility audit.',contact_sha256={p.relative_to(ROOT).as_posix():sha(p) for p in sorted((DERIVED/'audit').glob('*/*.jpg'))}))
    dec=json.loads((DATA/'pilot/agent_review_decisions.json').read_text(encoding='utf-8'))
    cells=loadlines(DATA/'pilot/cells_initial.jsonl');ocr={Path(r['image']).stem:r for r in loadlines(DATA/'pilot/cell_ocr.jsonl')}
    words=list(dict.fromkeys(r['headword_raw'] for r in cells)); issues=[];revisions=[]
    corr=collections.defaultdict(list)
    for r in dec['corrections']:corr[r['cell']].append(r)
    questions={r['cell']:r['note'] for r in dec['specific_questions']}
    tone_rx=re.compile('[¹²³⁴⁵0-9]+')
    positions={'first':0,'second':1,'third':2,'sixth':5,'last':-1}
    for c in cells:
        coord=c['excel_cell'];raw=c['excel_raw'];rid=c['record_id'];c['layout_status']='verified'
        c['book_entry_id']=f"{c['printed_page']:03}-{c['word_column']}"
        c['ocr_raw']=ocr[rid]['text'];c['ocr_engine']=ocr[rid]['engine'];c['reviewer']='agent:Codex';c['review_date']=DATE
        wi=words.index(c['headword_raw'])+1;approved=int(c['dialect_id']) in dec['accepted_excel_rows_by_word_index'][str(wi)]
        candidate=raw;c['agent_candidate']=raw if raw else None
        c['review_scope']='initial visual comparison of crop with Excel; numeric tones screened; unresolved symbol coding retained'
        c['comparison_sheet']=f'derived/pilot/review_sheets/w{wi:02}.png'
        c['diacritic_review_scope']='not_applicable' if not raw else 'mark presence/shape comparison; exact transcription accepted only where all relevant statuses verified'
        if not raw:
            c.update(blank_status='source_blank_agent_checked',text_status='not_applicable',diacritic_status='not_applicable',tone_status='not_applicable',transcription_diplomatic='')
            c['notes'].append('原格未见读音；不解释为无此词。')
        else:
            c.update(blank_status='not_blank',tone_status='verified',text_status='verified' if approved else 'needs_review')
            marks=any(unicodedata.combining(ch) for ch in raw) or '˞' in raw
            c['diacritic_status']='verified' if approved and marks else ('needs_review' if marks else 'not_applicable')
            if not approved:c['notes'].append('已做首轮对照，整格字形/附标编码尚未全部裁决。')
            # The source uses a dot-like mark for many syllabic nasals. Do not infer its Unicode from Excel.
            if '̩' in raw:
                c['diacritic_status']='needs_review';c['notes'].append('成音节标记：原图多为下点形，Excel U+0329；保留原录，符号映射需确认。')
            if re.search(r'(?:[ptk]|ts|tʂ|tɕ|ndʑ|ndʐ|ndz)h',raw):
                c['text_status']='needs_review';c['notes'].append('原书撇号形送气符号与Excel h写法不同；尚未生成忠实层替换。')
            if '?' in raw:
                c['text_status']='needs_review';c['diacritic_status']='needs_review';c['notes'].append('保留人工原录疑问标记。')
            if any(unicodedata.category(ch)=='Cf' for ch in raw):
                c['text_status']='needs_review';c['notes'].append('原录含零宽字符，保留并单列。')
        for change in corr[coord]:
            before=candidate
            if change['field']=='tone':
                matches=list(tone_rx.finditer(candidate));idx=positions[change['position']];m=matches[idx]
                assert m.group()==change['old'],(coord,m.group(),change)
                candidate=candidate[:m.start()]+change['new']+candidate[m.end():]
            elif change['field']=='segment':
                assert change['old'] in candidate,(coord,change)
                candidate=candidate.replace(change['old'],change['new'],1)
            elif change['field']=='annotation':
                m=list(tone_rx.finditer(candidate))[1];candidate=candidate[:m.end()]+'*'+candidate[m.end():]
            c['notes'].append(change['note']);c['text_status']='needs_review'
            revisions.append(dict(record_id=rid,excel_cell=coord,field=change['field'],old_value=before,new_candidate=candidate,decision=change.get('status','agent_local_correction'),note=change['note'],reviewer='agent:Codex',date=DATE,crop_path=c['crop_path'],scope='local field only; not approval of whole cell'))
        if coord in questions:c['notes'].append(questions[coord]);c['text_status']='needs_review'
        if raw:
            c['agent_candidate']=normalize_aspiration(candidate)
            if candidate!=c['agent_candidate']:c['notes'].append('依用户约定，送气h统一为U+2018撇号形；原录与OCR原串保持不变。')
            c['tone_sequence_checked']=tone_rx.findall(candidate)
            # Crowded type in L23 remains unresolved even at current native resolution.
            if coord=='L23':c['tone_status']='needs_review';c['notes'].append('长串字号过小，调值仍需高质量图像或人工再核。')
            if c['text_status']=='verified' and c['diacritic_status'] in ['verified','not_applicable'] and c['tone_status']=='verified':c['transcription_diplomatic']=normalize_aspiration(candidate)
        c['status']='verified' if c['transcription_diplomatic'] is not None else 'needs_review'
        if c['status']=='needs_review':issues.append(dict(record_id=rid,excel_cell=coord,pdf_page=c['pdf_page'],headword=c['headword_raw'],dialect_id=c['dialect_id'],text_status=c['text_status'],diacritic_status=c['diacritic_status'],tone_status=c['tone_status'],notes=' | '.join(c['notes']),crop_path=c['crop_path']))
    assert len(ocr)==672 and len(cells)==672
    savelines(DATA/'cells.jsonl',cells);savelines(DATA/'revisions.jsonl',revisions);savelines(DATA/'pilot/issues.jsonl',issues)
    flat=[]
    for c in cells:
        flat.append({k:json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else v for k,v in c.items()})
    write_csv(DATA/'pilot/cells.csv',flat,list(flat[0]));write_csv(DATA/'pilot/issues.csv',issues,list(issues[0]))
    write_csv(DATA/'pilot/revisions.csv',revisions,list(revisions[0]))
    dialects=[]
    with (DATA/'excel_csv/音系.csv').open(encoding='utf-8-sig',newline='') as f:phon=list(csv.reader(f))
    for c in [r for r in cells if r['headword_raw']==words[0]]:
        did=int(c['dialect_id']);dialects.append(dict(dialect_id=c['dialect_id'],name_vocabulary_excel=c['dialect_excel'],name_phonology_excel=phon[did+1][0],name_status='source_variants_preserved',notes='原书逐页异名保留，未统一更名。'))
    savelines(DATA/'dialects.jsonl',dialects)
    stats=dict(cells=len(cells),headwords=len(words),ocr_cells=len(ocr),layout_checked=len(cells),source_blank=sum(c['blank_status']=='source_blank_agent_checked' for c in cells),accepted_nonblank=sum(c['status']=='verified' and bool(c['excel_raw']) for c in cells),needs_review=len(issues),agent_local_revisions=len(revisions),human_reviewed=0,text_status=dict(collections.Counter(c['text_status'] for c in cells)),diacritic_status=dict(collections.Counter(c['diacritic_status'] for c in cells)),tone_status=dict(collections.Counter(c['tone_status'] for c in cells)),note='Initial pilot, not a complete gold standard. No OCR accuracy score until unresolved symbol conventions are adjudicated.')
    dump(DATA/'pilot/summary.json',stats)
    symbols=collections.defaultdict(lambda:dict(count=0,ids=[]))
    for c in cells:
        for ch in c['excel_raw']:
            if ord(ch)>127 or ch.isdigit():
                z=symbols[ch];z['count']+=1
                if c['record_id'] not in z['ids'] and len(z['ids'])<3:z['ids'].append(c['record_id'])
    inventory=[]
    for ch,z in sorted(symbols.items(),key=lambda kv:ord(kv[0])):
        inventory.append(dict(character=ch,codepoint=f'U+{ord(ch):04X}',unicode_name=unicodedata.name(ch,'UNNAMED'),category=unicodedata.category(ch),combining_class=unicodedata.combining(ch),excel_occurrences=z['count'],example_record_ids=';'.join(z['ids']),scope='Excel raw character inventory; not a source glyph mapping'))
    write_csv(DATA/'pilot/symbol_inventory.csv',inventory,list(inventory[0]))
    generate_html(cells)
    print(json.dumps(stats,ensure_ascii=False))

def generate_html(cells):
    # Relative links work when opened locally; all text comes from escaped JSON data.
    folder=ROOT/'reports';folder.mkdir(exist_ok=True)
    rows=[]
    for c in cells:
        esc=lambda s:html.escape(str(s if s is not None else ''))
        rows.append(f'<tr data-status="{c["status"]}"><td>{esc(c["book_entry_id"])}<br>{esc(c["record_id"])}<br>PDF {c["pdf_page"]} / 正文 {c["printed_page"]}<br>{esc(c["headword_raw"])} / {esc(c["dialect_excel"])} / {c["excel_cell"]}</td><td><a href="../{c["crop_path"]}"><img loading="lazy" src="../{c["crop_path"]}" alt="原格"></a></td><td class="ipa">{esc(c["excel_raw"])}<hr>{esc(c["ocr_raw"])}</td><td class="ipa">{esc(c["agent_candidate"])}<br><small>忠实层：{esc(c["transcription_diplomatic"]) if c["transcription_diplomatic"] is not None else "未裁决"}</small></td><td>{esc(c["status"])}<br>字形 {esc(c["text_status"])}<br>附标 {esc(c["diacritic_status"])}<br>调值 {esc(c["tone_status"])}<p>{esc("；".join(c["notes"]))}</p></td></tr>')
    text='''<!doctype html><html lang="zh-CN"><meta charset="utf-8"><title>24词OCR首轮校核</title><style>body{font:15px system-ui;margin:20px}table{border-collapse:collapse;width:100%}td,th{border:1px solid #ccc;padding:9px;vertical-align:top}td:first-child{width:16%}td:nth-child(2){width:30%}img{width:100%;image-rendering:auto}.ipa{font:19px "Charis SIL","Doulos SIL","Segoe UI",sans-serif;overflow-wrap:anywhere}small{font-size:14px}thead{position:sticky;top:0;background:white}input,select{font-size:17px;margin:8px}</style><h1>24词OCR首轮校核</h1><p>原书裁片、Excel原录、本机OCR候选与agent校核分层保存。needs_review不是已确认转写。当前无人工审定记录。点击裁片可放大。此页只读；修订请另存，勿改原始CSV。</p><input id="q" placeholder="词目、语言点、Excel格或编号"><select id="status"><option value="">全部</option><option>needs_review</option><option>verified</option></select><span id="count"></span><table><thead><tr><th>定位</th><th>扫描原格</th><th>Excel原录 / 本机OCR</th><th>agent候选 / 忠实层</th><th>状态与疑点</th></tr></thead><tbody>'''+''.join(rows)+'''</tbody></table><script>const rows=[...document.querySelectorAll('tbody tr')];function filter(){let q=document.querySelector('#q').value.toLowerCase(),s=document.querySelector('#status').value,n=0;for(let r of rows){let show=r.textContent.toLowerCase().includes(q)&&(!s||r.dataset.status===s);r.hidden=!show;if(show)n++}document.querySelector('#count').textContent=n+'格'}document.querySelector('#q').oninput=filter;document.querySelector('#status').onchange=filter;filter()</script></html>'''
    (folder/'pilot_review.html').write_text(text,encoding='utf-8')

if __name__=='__main__':main()
