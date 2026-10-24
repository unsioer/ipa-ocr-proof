# -*- coding: utf-8 -*-
"""LB17: preserve the scanned left edge of continuation pages."""
from pathlib import Path
source=(Path(__file__).parent/'ocr_lane_A.py').read_text(encoding='utf8')
source=source.replace("H*.35", "H*.18")
source=source.replace("print(quad.tolist(),ys,xs,flush=True)", """# Continuation pages have their outer left vertical line at the physical
    # scan edge, interrupted by binding. Restore only that observed boundary.
    if len(xs)==expected_columns and expected_columns==4 and xs[0]>200:
        xs=[0]+xs
    print(quad.tolist(),ys,xs,flush=True)""")
exec(compile(source,__file__,'exec'))

