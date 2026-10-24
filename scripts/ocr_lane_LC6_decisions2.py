# -*- coding: utf-8 -*-
import json,csv
from pathlib import Path
from datetime import datetime
b='D498_501';root=Path('.'); rows=list(csv.DictReader((root/f'data/ocr/{b}_visual_readings.tsv').open(encoding='utf8'),delimiter='\t'))
changes=[(521,6,1,'to̠¹³','二读确认o下横。'),(521,21,2,'dɑ⁵³','同初稿不造修订。'),(522,12,4,'mi̠³³miᴀ⁵⁵','同初稿不造修订。'),(523,12,1,'mi̠³³miᴀ⁵⁵','二读补第一音节i下横。'),(524,10,4,'lε³³nɯ̠³³','二读宽口u形为ɯ，下横保留。'),(524,23,4,'hε⁵⁵ 或 hi⁵⁵','同初稿不造修订。')]
changes=[x for x in changes if next(r for r in rows if int(r['pdf_page'])==x[0] and int(r['dialect_id'])==x[1])[f'c{x[2]}']!=x[3]]
issues=[dict(page=522,row=9,column=1,code='SOURCE_THREE_DIGIT_TONE',message='原印213三位调目视照录。'),dict(page=524,row=8,column=4,code='SOURCE_TONE_ABSENT',message='原图kuᴀ下横后未见上标调值，不补造数字。'),dict(page=523,row=6,column=2,code='LEGACY_VOWEL_SHAPE',message='n后为衬线舌尖元音形，暂记ɪ，可能需与ʅ分型，待符号册。'),dict(page=522,row=4,column=1,code='LEGACY_ONSET_SHAPE',message='原声母h形有拱顶，暂记ɦ；原送气撇号同时可见，保留并待符号册。')]
d=dict(reviewer='agent:Codex-LC6',review_date=datetime.now().astimezone().isoformat(),scope='实际查看四页原嵌图、四张放大页头、四张overlay及全部16张七行review初读；独立TSV落盘后再次查看全部16张review，逐格复核文字、调值、附标、空白。页499第一头词另十倍裁图确认捂。Windows OCR未运行。',policies=dict(legacy_glyphs='ɪᴀɣɒɷʂʅʐʑʉεɦ',legacy_glyph_message='旧式字形按原图暂编码，符号册未定，不凭音系改写。',combining_message='附标已对图观察；下横、下点、下圈、鼻化与Unicode映射仍待人工复核。'),corrections=[dict(page=p,row=r,column=c,new=v,reason=why) for p,r,c,v,why in changes],specific_issues=issues,tone_needs_review=[[524,8,4]])
(root/f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
