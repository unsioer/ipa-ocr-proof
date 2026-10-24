# coding:utf-8
from pathlib import Path
p=Path('scripts/ocr_lane_C5_finalize.py');s=p.read_text(encoding='utf-8').replace("if marks or '[?]' in value else", "if marks or '[?]' in value or decisions.get('source_annotations',{}).get(r['record_id']) else");p.write_text(s,encoding='utf-8')
