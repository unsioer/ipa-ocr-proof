# -*- coding: utf-8 -*-
"""Persist batch002 explicit image judgments; no automatic source application."""
import collections,hashlib,json
from datetime import datetime,timezone
from pathlib import Path
from evaluate_confirmed import write_csv

ROOT=Path(__file__).absolute().parents[1]
folder=ROOT/'data/targeted_reviews/pattern-20261112'
report=ROOT/'reports/pattern-review-20261112'
EDITS={1:[('mer','mɛr')],2:[('mer','mɛr')],3:[('ʑi̠','ʐi'),('mu','mɯ')],4:[('ʑi','ʐi'),('mu','mɯ')],
    5:[('mə','mə˞')],6:[('mə','mə˞')],7:[('ʑi','ʐi')],8:[('ʑi̠','ʐi')],9:[('mɤ','mʏ')],10:[('mɤ','mʏ')],
    14:[('lɤ','ly')],18:[('dʑʌ','dʐʌ')],19:[('tɕ‘i','tɕ‘ɪ'),('ɣuɿ','ɣɯ')],20:[('tɕ‘i','tɕ‘ɪ')],23:[('dʑʌ','dʐʌ')],24:[('ɿ','ɪ')]}
REASONS={
 1:'mer元音开口为ɛ，保留其余音节。',2:'mer元音开口为ɛ，保留其余音节。',
 3:'z系下钩在声母基线以下，非i下横线；末音节元音为多竖笔ɯ。',4:'z系下钩在声母基线以下，末音节元音为多竖笔ɯ。',
 5:'mə音节ə右侧有卷曲/儿化形，记ə˞；不改前两个音节。',6:'两个mə音节ə右侧均有卷曲/儿化形，分别记ə˞。',
 7:'ʑi位置原图为下钩z系字母，改ʐi；其他元音和附标未全量裁决。',8:'声母z下钩不应分解成ʑ及i下横线；改为ʐi。',
 9:'m后为小型大写Y形，记ʏ而非ɤ；第二音节未裁决。',10:'m后为小型大写Y形，记ʏ而非ɤ。',
 11:'ɦ与o之间未见独立送气撇号，保留当前ɦo，不按模式补送气。',
 12:'首a/ɑ字形对应仍需同字体符号册对照；保留当前a，不按同点既往修订强改。',
 13:'首a/ɑ字形对应仍需同字体符号册对照；保留当前a。',
 14:'末音节为ly，y有下伸笔；ts/ʂ旧字形及末端舌尖元音另留疑点，不依模式强改。',
 15:'原图ɑ为小写单层形，区别于本书小型大写A，保留ɑ。',16:'原图ɑ为小写单层形，区别于小型大写A，保留ɑ。',
 17:'s下方可见卷曲形，不能据同点历史ts‘u建议直接去卷舌；旧字形编码待符号册对照。',
 18:'d后z系字母下钩在基线以下，改dʐʌ；其他音节未裁决。',
 19:'首音节元音为上下均有横衬线的ɪ；后一个音节γ后为单个ɯ形，不是uɿ两字符。',
 20:'首音节元音为上下均有横衬线的ɪ；后音节ɡu仍为普通u，保留。',
 21:'目标t送气音节未见明确卷舌下钩，保留t‘u；其他音节附标不在本次范围。',
 22:'目标t送气音节未见明确卷舌下钩，保留t‘u；第二变体未全量校验。',
 23:'d后z系字母下钩在基线以下，改dʐʌ；前两个音节另待核。',
 24:'首音节元音为直立且上下有横衬线的ɪ，区别于ɿ上钩；声母编码及mə另待核。',
}
UNRESOLVED={12,13,17}
ISSUES={3:'声母旧式下钩字形编码仍可提交符号册复核，本次基于图形及既有人工用法提出候选。',
 5:'hɑ̠音节附标未本轮逐项复核。',9:'第二音节鼻音和元音可能与ŋɤ不符，另留疑点。',
 12:'a/ɑ未裁决。',13:'a/ɑ未裁决。',14:'ts/ʂ及首音节舌尖元音另待核。',17:'ts/ʂ旧字形编码未裁决。',
 18:'中间音节mɒ/mω及末t‘ɤ/t‘y另待核。',19:'后部pie中的i可能有下附标；未全量裁决。',
 23:'首音节mɤ/mʏ、第二音节ʑ/ʐ另待核。',24:'声母旧字形编码和末mə儿化形另待核。'}

rows=json.loads((folder/'batch002.json').read_text(encoding='utf-8'));decisions=[]
for i,r in enumerate(rows,1):
    old=r['current_value'];new=old
    for a,b in EDITS.get(i,[]):
        assert a in new,(i,a);new=new.replace(a,b)
    decisions.append(dict(record_id=r['record_id'],batch_index=i,reviewer='agent:Codex-multimodal',reviewed_at=datetime.now(timezone.utc).isoformat(),
        action='targeted_agent_visual_review_not_human_confirmation',outcome='correction_proposed' if old!=new else 'needs_review' if i in UNRESOLVED else 'target_retained',
        old_value=old,proposed_value=new,review_scope='仅REASONS所列目标音节/字形；非整格认证',reason=REASONS[i],additional_issue=ISSUES.get(i,''),
        base_fingerprint=r['base_fingerprint'],expected_revision=r['expected_revision'],crop_path=r['crop_path'],crop_sha256=hashlib.sha256((ROOT/r['crop_path']).read_bytes()).hexdigest(),
        pdf_page=r['pdf_page'],printed_page=r['printed_page'],page_image=r['page_image'],bbox_image=r['bbox_image'],polygon_image=r['polygon_image'],
        full_cell_verified=False,text_status='unreviewed',diacritic_status='needs_review' if i in ISSUES else 'unreviewed',tone_status='unreviewed',source_modified=False,
        image_evidence=[f'derived/pattern-review-20261112/batch002-{(i-1)//12+1:02}.png']))
p=folder/'batch002-agent-reviews.jsonl'
if p.exists():raise FileExistsError(p)
p.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in decisions),encoding='utf-8')
fields=['record_id','pdf_page','outcome','old_value','proposed_value','review_scope','reason','additional_issue','crop_path','crop_sha256','base_fingerprint','full_cell_verified']
write_csv(report/'第二批逐格核查.csv',[{k:r[k] for k in fields} for r in decisions],fields)
print(dict(collections.Counter(r['outcome'] for r in decisions)))
