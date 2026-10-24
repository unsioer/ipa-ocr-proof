# -*- coding: utf-8 -*-
from pathlib import Path
import csv,json,datetime
batch='C273_276'
p=Path(f'data/ocr/{batch}_headwords.json');meta=json.loads(p.read_text(encoding='utf-8'));meta[0]['words'][0]='坟地';p.write_text(json.dumps(meta,ensure_ascii=False,indent=2),encoding='utf-8')
# Correct the identified header in page metadata and initial unreviewed layout only.
p=Path('data/ocr/pages/p0296/manifest.json');m=json.loads(p.read_text(encoding='utf-8'));m['words'][0]='坟地';p.write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf-8')
p=Path('data/ocr/pages/p0296/cells_initial.jsonl');rows=[json.loads(x) for x in p.read_text(encoding='utf-8').splitlines()];[r.update(headword_raw='坟地') for r in rows if r['word_column']==1];p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf-8')
p=Path('data/ocr/pages/p0296/headwords.csv')
with p.open('w',encoding='utf-8-sig',newline='') as o:
 w=csv.writer(o);w.writerow(['book_entry_id','headword_raw','word_column']);[w.writerow([f'273-{i}',v,i]) for i,v in enumerate(meta[0]['words'],1)]
Path(f'data/ocr/{batch}_metadata_revisions.json').write_text(json.dumps([dict(pdf_page=296,field='words[0]',old='坡地',new='坟地',reason='原页字头另裁放大，右部为文；独立核为坟地。',evidence='derived/ocr/p0296/header-detail.png')],ensure_ascii=False,indent=2),encoding='utf-8')
d=dict(reviewer='agent:Codex-C7',review_date=datetime.datetime.now().astimezone().isoformat(),scope='实际原页、overlay及全部四张七行图初读；初稿TSV落盘后再次实际查看全部四张行图逐格核调值、附标、空白、长串和边界。',policies=dict(legacy_glyphs='ᴀᴇɿɤɒɯʑʐʂɦɕɬω',legacy_glyph_message='原书旧式基字的Unicode对应暂收，待符号册及人工裁决，不按音系补字。',combining_message='可见下附标/鼻化已对图；下点、圈、横及鼻化的编码附着需人工确认。'),corrections=[],specific_issues=[],tone_needs_review=[])
fixes=[(296,13,2,'tsɒ³³ mɒ³³ kω⁵⁵ ʑi³³','二读第三音节为omega形，初读ɯ改为暂记ω，编码待符号册。'),(296,13,4,'gɒ⁴⁴ ts‘ω²¹','二读末音节omega形与普通ɯ有别，暂记ω。'),(297,21,1,'k‘æ²¹ tʂω³³','二读末元音为omega形，暂记ω。'),(297,21,2,'n̥i²¹ bω³³','二读末元音为omega形，暂记ω。'),(297,21,3,'ʑʌ⁵⁵ bω³³','二读末元音为omega形，暂记ω。'),(296,17,1,'ṃ⁵⁵ be³³ ṃ⁵⁵ di²¹','二读两个鼻音下方呈点形，改暂记下点U+0323；是否表成音节须另核。'),(296,17,4,'ɣᴀ³³ ṃ²¹','二读鼻音下方点形，暂记0323，不预定音系解释。'),(297,4,2,'ṇ³³ bɤ³³','二读鼻音下为点状，初读竖线改暂记下点，编码仍待核。'),(298,28,3,'a⁵⁵ṇ³³tɕᴇ³³ty⁵⁵','二读鼻音下点形，改暂记0323，需人工核字形。'),(298,28,4,'a⁵⁵ṇ³³tɕᴇ³³ty⁵⁵','二读鼻音下点形，改暂记0323，需人工核字形。'),(299,28,1,'a⁵⁵ṇ³³k‘ɯ⁵⁵ty⁵⁵','二读鼻音下点形，改暂记0323，需人工核字形。')]
for page,row,col,val,reason in fixes:d['corrections'].append(dict(page=page,row=row,column=col,new=val,reason=reason))
for page,row,col,msg,code in [(296,6,4,'末调原印清楚为34，照录；是否原书误排另待人工，不改为常见调值。','SOURCE_TONE_QUERY'),(296,23,1,'t下部竖笔延伸下弯，暂记tɭi；单字母/复合字母身份待符号册。','SOURCE_GLYPH_REVIEW'),(296,19,1,'首音节衬线舌尖元音暂记ɿ，身份待符号册。','SOURCE_GLYPH_REVIEW'),(296,10,2,'独立带下钩c暂记ç，不属于组合附标，字母身份待符号册。','SOURCE_GLYPH_REVIEW'),(298,21,1,'独立带下钩c暂记ç，需符号册确认，非组合附标。','SOURCE_GLYPH_REVIEW'),(299,17,2,'独立带下钩c暂记ç，需符号册确认，非组合附标。','SOURCE_GLYPH_REVIEW')]:d['specific_issues'].append(dict(page=page,row=row,column=col,code=code,message=msg))
Path(f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf-8')
