# -*- coding: utf-8 -*-
from pathlib import Path
import json,fitz
root=Path('.').absolute();source=next(s for s in json.loads((root/'data/source_manifest.json').read_text(encoding='utf-8'))['sources'] if s['file'].endswith('.pdf'))
with fitz.open(root/source['file']) as doc:
    for n in range(116,120):
        folder=root/f'derived/ocr/p{n:04}';folder.mkdir(parents=True,exist_ok=True)
        info=doc[n-1].get_image_info(xrefs=True)[0];fitz.Pixmap(doc,info['xref']).save(str(folder/'source.png'))
        print(n)
