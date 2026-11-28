# -*- coding: utf-8 -*-
"""Persist explicit agent visual decisions, never apply statistical replacements.

These decisions reproduce the agent's image inspection on 2026-11-12.
Rerunning this file does not constitute a new visual check.
"""
import collections
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path
from evaluate_confirmed import write_csv

ROOT=Path(__file__).absolute().parents[1]
FOLDER=ROOT/'data/targeted_reviews/pattern-20261112'
REPORT=ROOT/'reports/pattern-review-20261112'

# Explicit source-image decisions; numbers are stable batch001 positions.
GAMMA_CHANGE={2,3,4,5,8,9,10,11,21,22,23,42}
LY_CHANGE={3,4,5}
MER_CHANGE={45,46}
UNRESOLVED={18,39,48}
ADDITIONAL={
    2:'ɣ音节上方可见弧线，连读/组合记号编码未裁决；不能把本格整体标为已核。',
    4:'本次同时核到ly；m下附标及末尾舌尖元音不在本次裁决范围。',
    13:'n附近下附标形状与当前下横线可能不一致，另留疑点。',
    18:'中间元音看似y而非ɤ；n下标形状也需扩大原页核查，本次不猜定整格。',
    21:'前音节z系下钩字形与当前ʑ可能不一致，待专门对照符号册。',
    23:'前音节z系下钩字形与当前ʑ可能不一致，待专门对照符号册。',
    39:'ɣ后的u/ɯ笔画在现有切片上仍难稳定区分；另见p‘i的i下横线疑点，保留当前值。',
    44:'首元音原图为小型大写E形，当前ε需另核；本次仅核ɣu，不据模式改整格。',
    45:'tɕ‘i音节i下横线另待复核；本次只裁决mer内的e/ɛ。',
    46:'tɕ‘i音节附标另待复核；本次只裁决mer内的e/ɛ。',
    48:'两个mə音节末端有右侧卷曲形，是否分别编码ə˞需符号册/原页对照，本次保留并存疑。',
}


def main():
    rows=json.loads((FOLDER/'batch001.json').read_text(encoding='utf-8'))
    path=FOLDER/'batch001-agent-reviews.jsonl'
    if path.exists():raise FileExistsError('Preserve existing visual decisions')
    timestamp=datetime.now(timezone.utc).isoformat();decisions=[]
    for index,r in enumerate(rows,1):
        old=r['current_value'];new=old;reasons=[];scope=[]
        if index<=44:
            scope.append('ɣu候选音节：ɣ后元音u/ɯ；其上标数字对照切片，但其他音节未全量校验')
            if index in GAMMA_CHANGE:
                assert 'ɣu' in new;new=new.replace('ɣu','ɣɯ')
                reasons.append('对照来源切片，目标元音可见ɯ的多竖笔形，区别于普通u；逐格视觉更正，不按调查点自动补字。')
            elif index==39:
                reasons.append('目标元音低清，u/ɯ仍存疑，不作更正。')
            else:
                reasons.append('目标元音与普通u字形一致，保留；这是统计混淆模式的反例，不自动替换。')
        if index in LY_CHANGE:
            assert 'lɤ' in new;new=new.replace('lɤ','ly');scope.append('l后元音ɤ/y')
            reasons.append('原图l后为带下伸笔的y形，修订lɤ→ly。')
        if index in MER_CHANGE:
            assert 'mer' in new;new=new.replace('mer','mɛr');scope.append('mer音节e/ɛ')
            reasons.append('原图m与r之间为开口ɛ形，不是带横画的e。')
        if index==47:
            assert 'ʑi' in new;new=new.replace('ʑi','ʐi');scope.append('ʑi音节z系字母下钩/上卷曲位置')
            reasons.append('原图z系字母卷曲在基线以下，修订ʑ→ʐ；未改变i、22调值及其他音节。')
        if index==48:scope.append('两个mə音节右侧儿化形；未裁决')
        if index in ADDITIONAL:reasons.append(ADDITIONAL[index])
        status='correction_proposed' if new!=old else 'needs_review' if index in UNRESOLVED else 'target_retained'
        decisions.append(dict(record_id=r['record_id'],batch_index=index,reviewer='agent:Codex-multimodal',reviewed_at=timestamp,
            action='targeted_agent_visual_review_not_human_confirmation',outcome=status,old_value=old,proposed_value=new,
            review_scope=scope,reason=reasons,base_fingerprint=r['base_fingerprint'],expected_revision=r['expected_revision'],
            crop_path=r['crop_path'],crop_sha256=hashlib.sha256((ROOT/r['crop_path']).read_bytes()).hexdigest(),page_image=r['page_image'],
            pdf_page=r['pdf_page'],printed_page=r['printed_page'],bbox_image=r['bbox_image'],polygon_image=r['polygon_image'],
            text_status='needs_review' if index in UNRESOLVED else 'unreviewed',diacritic_status='needs_review' if index in ADDITIONAL else 'unreviewed',
            tone_status='unreviewed',layout_status=r['layout_status'],full_cell_verified=False,additional_issue=ADDITIONAL.get(index,''),
            image_evidence=[f'derived/pattern-review-20261112/batch001-{(index-1)//12+1:02}.png'],source_modified=False))
    path.write_text(''.join(json.dumps(d,ensure_ascii=False)+'\n' for d in decisions),encoding='utf-8')
    write_csv(REPORT/'首批逐格核查.csv',[dict(record_id=d['record_id'],PDF页=d['pdf_page'],outcome=d['outcome'],old_value=d['old_value'],proposed_value=d['proposed_value'],review_scope='；'.join(d['review_scope']),reason='；'.join(d['reason']),crop_path=d['crop_path'],crop_sha256=d['crop_sha256'],base_fingerprint=d['base_fingerprint'],full_cell_verified=False) for d in decisions],['record_id','PDF页','outcome','old_value','proposed_value','review_scope','reason','crop_path','crop_sha256','base_fingerprint','full_cell_verified'])
    summary=dict(batch_cells=len(rows),outcomes=dict(collections.Counter(d['outcome'] for d in decisions)),full_cells_verified=0,human_confirmations_added=0,
        gamma_corrections=len(GAMMA_CHANGE),ly_corrections=len(LY_CHANGE),mer_corrections=len(MER_CHANGE),retroflex_corrections=1,
        policy='Partial segment-level image checks only; proposed derivatives, no source edits and no reviews.jsonl writes; existing human work takes precedence. Revalidate fingerprints/revisions before any future application.')
    (FOLDER/'batch001-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))


if __name__=='__main__':main()
