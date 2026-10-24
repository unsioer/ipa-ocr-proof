# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
p=Path('data/ocr/D770_773_review_decisions.json')
d=dict(reviewer='agent:Codex-LA15',review_date=datetime.now().astimezone().isoformat(timespec='seconds'),scope='实际4原图、4overlay、16张七行review初读，TSV落盘后全部16片二读及4页页头放大；逐格调值附标空白与边缘核查。',policies=dict(legacy_glyphs='ᴀʌɪɿʅʑʂʐɣɯɔəεʊɒɬǫɷ',legacy_glyph_message='旧式字形编码仍需符号册裁定，不按音系补写。',combining_message='已对图检查附标，细小附标编码及附着保留人工复核。'),corrections=[dict(page=794,row=9,column=1,new='t‘ær̠²¹³',reason='二读下横位于r脚下，修正初读附着。'),dict(page=794,row=9,column=2,new='vær̠²¹³',reason='二读下横位于r脚下，修正初读附着。')],specific_issues=[dict(page=794,row=4,column=2,code='GLYPH_SEQUENCE_UNCERTAIN',message='ti后衬线竖形元音与同一字形双印不易判定，保留初读tiɪ待符号册。'),dict(page=796,row=23,column=4,code='CONSONANT_VOWEL_UNCERTAIN',message='送气后衬线竖形暂记ɪ，不能确定旧式舌尖元音编码。')],tone_needs_review=[])
p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
