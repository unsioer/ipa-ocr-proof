# -*- coding: utf-8 -*-
import json,csv
from pathlib import Path
from datetime import datetime
b='D490_493';root=Path('.');rows=list(csv.DictReader((root/f'data/ocr/{b}_visual_readings.tsv').open(encoding='utf8'),delimiter='\t'))
changes=[(513,8,1,'mɒ̠²¹','二读辨认闭口旧式元音，不是单独b；原下横保留。'),(513,15,2,'sɪ̠³³','二读补原图ɪ下横。'),(513,27,2,'çi̠³³','二读补i下横。'),(514,11,3,'ʂʉ̠²²','二读原ʉ下横清楚。'),(514,25,3,'ɣɣ̤³³to²¹','二读下方呈两点形，暂记下双点并保留编码疑点。'),(515,11,1,'tʂɯ²²lɪ²²','二读确认两段22，初稿相同，不造修订。')]
changes=[x for x in changes if next(r for r in rows if int(r['pdf_page'])==x[0] and int(r['dialect_id'])==x[1])[f'c{x[2]}']!=x[3]]
issues=[dict(page=514,row=9,column=2,code='SOURCE_THREE_DIGIT_TONE',message='原书三位调213目视保留。'),dict(page=514,row=21,column=4,code='FAINT_DIACRITIC',message='末音节a上方鼻化短痕较浅，候选保留并待人工。'),dict(page=513,row=8,column=1,code='LEGACY_VOWEL_SHAPE',message='旧式闭口元音与b形相似，暂记ɒ，编码待符号册核。')]
d=dict(reviewer='agent:Codex-LC6',review_date=datetime.now().astimezone().isoformat(),scope='实际查看四页原嵌图、放大页头、四张overlay及全部16张七行review初读；独立TSV落盘后再查看全部16张review，逐格复核文字、调值、附标与空白。Windows OCR未运行。',policies=dict(legacy_glyphs='ɪᴀɣɒɷʂʅʐʑʉε',legacy_glyph_message='旧式印刷字形按图暂编码，符号册未裁决；不可凭音系替换。',combining_message='已对图观察下横/下点/下双点/齿化/鼻化，附标Unicode映射或微小笔画仍待人工核定。'),corrections=[dict(page=p,row=r,column=c,new=v,reason=why) for p,r,c,v,why in changes],specific_issues=issues,tone_needs_review=[])
(root/f'data/ocr/{b}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
