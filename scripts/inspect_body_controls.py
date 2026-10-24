# -*- coding: utf-8 -*-
from pathlib import Path
import json,hashlib,fitz
root=Path('.').absolute(); source=json.loads((root/'data/source_manifest.json').read_text(encoding='utf-8'))['sources'][0]
path=root/source['file']; assert hashlib.sha256(path.read_bytes()).hexdigest()==source['sha256']
folder=root/'derived/ocr-control';folder.mkdir(parents=True,exist_ok=True)
with fitz.open(path) as doc:
    for n in [337,338,346,399]:
        info=doc[n-1].get_image_info(xrefs=True)[0]; pix=fitz.Pixmap(doc,info['xref']);pix.save(str(folder/f'p{n:04}.png'));print(n,pix.width,pix.height)
