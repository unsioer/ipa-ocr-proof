# -*- coding: utf-8 -*-
from pathlib import Path
p=Path('scripts/finalize_lane_A.py').read_text(encoding='utf-8')
p=p.replace("marks = [c for c in value if unicodedata.combining(c)]", "marks = [c for base in value if base != 'ç' for c in unicodedata.normalize('NFD', base) if unicodedata.combining(c)]")
Path('scripts/ocr_lane_A10_finalize.py').write_text(p,encoding='utf-8')
