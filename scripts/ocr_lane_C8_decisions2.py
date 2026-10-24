# -*- coding: utf-8 -*-
import json
from pathlib import Path
from datetime import datetime
batch='C293_296'
p=Path('data/ocr/C285_288_review_decisions.json');base=json.loads(p.read_text(encoding='utf8'))
d=dict(reviewer='agent:Codex-C8',review_date=datetime.now().astimezone().isoformat(),scope='Actual original images, overlays, 16 seven-row sheets first read; TSV saved, then all 16 sheets actually viewed again for second inspection.',policies=base['policies'],corrections=[],specific_issues=[dict(page=319,row=21,column=3,code='SOURCE_TONE_ABSENT',message='首音节tʂ‘ʌ后原图未见上标调值；保持原串，不能从其他格推补，须人工复核排印。'),dict(page=316,row=13,column=4,code='LEGACY_VOWEL_SHAPE',message='b后旧式圆底元音暂记ɑ，需符号册形码核定。'),dict(page=319,row=4,column=2,code='SOURCE_ASPIRATION_AFTER_H',message='原图h形字母后可见撇号，暂记ɦ‘，独立保留不改成普通h。')],tone_needs_review=[[319,21,3]])
Path(f'data/ocr/{batch}_review_decisions.json').write_text(json.dumps(d,ensure_ascii=False,indent=2),encoding='utf8')
r=Path('reports/ocr/C285_288.md');s=r.read_text(encoding='utf8').replace('附标待核120格，开放问题270格','附标待核121格，开放问题271格').replace('二读1条修订','二读及定点补看共3条修订').replace('688条warning','690条warning')
s+='- 主代理抽样提示后，独立5倍原crop确认r01c04两处漏下横、r01c02的ᴀ/末元音漏下横，修订已同步cells/reviews/摘要及导出；第二变体e未见明确独立下标，未补。\n';r.write_text(s,encoding='utf8')
