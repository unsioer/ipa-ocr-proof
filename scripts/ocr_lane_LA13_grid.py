# -*- coding: utf-8 -*-
from pathlib import Path
s=Path('scripts/ocr_lane_A.py').read_text(encoding='utf8')
s=s.replace("if len(ys)!=30 or len(xs)!=expected_columns+1:", "if expected_columns==4 and len(xs)==4 and xs[0]>200 and len(ys)==30 and CURRENT_PAGE==754:\n        # PDF754 left outer line reaches the page edge and is discontinuous; observed source edge, no row interpolation.\n        xs.insert(0, 0)\n    if len(ys)!=30 or len(xs)!=expected_columns+1:")
s=s.replace("n=meta['pdf_page'];folder", "global CURRENT_PAGE\n        n=meta['pdf_page'];CURRENT_PAGE=n;folder")
exec(compile(s,__file__,'exec'))
