# -*- coding: utf-8 -*-
import json,io
from pathlib import Path
from PIL import Image
f=Path('derived/ocr/p0810'); im=Image.open(io.BytesIO((f/'source.png').read_bytes())); im.crop((475,210,730,254)).resize((1020,176)).save(f/'r01c03-context.png')
# -*- coding: utf-8 -*-
import json
from pathlib import Path
f=Path('data/ocr/pages/p0810');rid='yndy2016-p0810-t01-r01-c03';ann=dict(type='source_text_overflow',message='原书长串属于每（天）列；末上标33越右格线，已另裁完整上下文对图，非每（人）列内容。末声母ŋɖ形编码待人工。',context_crop_path='derived/ocr/p0810/r01c03-context.png',context_bbox_image=[475,210,730,254],context_image_scale=4,coordinate_origin='original_source_top_left')
for name in ['cells.jsonl','reviews.jsonl']:
 rows=[json.loads(s) for s in (f/name).read_text(encoding='utf8').splitlines()]
 for r in rows:
  if r['record_id']==rid:r.update(context_crop_path=ann['context_crop_path'],source_annotations=[ann])
 (f/name).write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows),encoding='utf8')
m=json.loads((f/'manifest.json').read_text(encoding='utf8'));m['layout_review']['result']='28行和4词列真实格线已核；r01c03末上标越右格线，格多边形不变，另存完整上下文裁图。';m['quality_notes']=['r01c03 source text overflow; context crop preserved; 150dpi tiny marks remain uncertain'];(f/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2),encoding='utf8')
