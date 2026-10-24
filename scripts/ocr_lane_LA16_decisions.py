# -*- coding:utf-8 -*-
from pathlib import Path
import json,datetime
p=Path('data/ocr/D806_808_review_decisions.json')
d=dict(reviewer='agent:Codex-LA16',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),scope='实际查看3张原嵌图、3张overlay、12张七行放大切片初读；初稿TSV落盘后再次实际查看全部12片逐格二读，3张页头放大；核调值/空白/附标/多读/语法括注。',policies=dict(legacy_glyphs='ᴀɪɣʑʂʅɕəεɔɯʉɭȵʐ',legacy_glyph_message='原书旧式字形及Unicode映射暂存待符号册裁决，不按音系补字。',combining_message='已对图检查附标位置，细小字形与Unicode映射仍需人工核查。'),corrections=[dict(page=831,row=7,column=3,new='ma²¹dʐu̠³³',reason='二读补末音u下横，初读漏录。'),dict(page=831,row=16,column=1,new='dʐɑ̠³³',reason='二读补元音ɑ下横，初读漏录。'),dict(page=830,row=23,column=1,new='dʐɑ̠³³',reason='二读补元音ɑ下横，初读漏录。')],specific_issues=[],tone_needs_review=[])
def issue(page,row,col,code,msg):d['specific_issues'].append(dict(page=page,row=row,column=col,code=code,message=msg))
issue(829,9,1,'SOURCE_THREE_DIGIT_TONE','原印213照录，不自动改调。')
issue(829,19,1,'LOWER_MARK_SHAPE_UNRESOLVED','三个u下可见小弧/短标，暂以0320保留定位；下弧形或短横具体编码需人工裁决。')
issue(830,1,2,'NASAL_GLYPH_UNCERTAIN','n系字形下左延伸，暂记ȵ；扫描微小，需符号册比对，非人工审定。')
issue(830,13,1,'SOURCE_SYLLABLE_NO_VOWEL','末音原图b后直接44，未补元音。')
issue(831,1,1,'SOURCE_GRAMMAR_NOTE','原书或及被动态括注原样保留，不拆散读音关联。')
for row in range(1,29):issue(830,row,4,'SOURCE_OUTER_BORDER_CLIPPED','原扫描最右外框不在可见域；定位只到扫描边缘，不推断域外。28行与左列界及横线均已对图。')
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
