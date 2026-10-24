# -*- coding: utf-8 -*-
"""Preserve LC3 visual review decisions; no OCR or new review is performed here."""
import json,datetime
from pathlib import Path
base=json.loads(Path('data/ocr/D422_425_review_decisions.json').read_text(encoding='utf8'))
base.update(reviewer='agent:Codex-LC3',review_date=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),corrections=[],specific_issues=[],tone_needs_review=[])
for row in range(1,29):
 for col in [2,3]:base['specific_issues'].append(dict(page=460,row=row,column=col,code='HEADWORD_GLYPH_CHECK',message='第二头词暂记踮、第三暂记蹲；原字形细部待人工确认，header-detail.png保存证据，不改变来源列。'))
base['specific_issues'].append(dict(page=460,row=9,column=4,code='SOURCE_THREE_DIGIT_TONE',message='原图及二读调值213清楚，照录原印，不缩减为21或13。'))
# Only write this file when reproducing the first completed LC3 batch.
if __name__=='__main__':Path('data/ocr/D434_437_review_decisions.json').write_text(json.dumps(base,ensure_ascii=False,indent=2),encoding='utf8')
