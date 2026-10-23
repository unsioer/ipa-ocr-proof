"""Generate page plan and summarize existing page results; never runs OCR or changes sources."""
import csv
import json
from pathlib import Path

ROOT=Path(__file__).absolute().parents[1]

def main():
    with (ROOT/'data/pages.csv').open(encoding='utf-8-sig',newline='') as f:pages=list(csv.DictReader(f))
    batches={};seq=1
    for start,end,size in [(32,35,4),(36,399,12),(401,831,12)]:
        for lo in range(start,end+1,size):
            hi=min(end,lo+size-1)
            for n in range(lo,hi+1):batches[n]=(f'B{seq:03}',lo,hi)
            seq+=1
    controls={337,338,346,399,401}
    completed={}
    for n in batches:
        result=ROOT/f'data/ocr/pages/p{n:04}/manifest.json'
        cells=result.with_name('cells.jsonl')
        if result.exists() and cells.exists():
            m=json.loads(result.read_text(encoding='utf-8'))
            if m.get('stage')=='agent_reviewed_with_open_issues':
                actual=sum(bool(s.strip()) for s in cells.read_text(encoding='utf-8').splitlines())
                assert actual==m['cell_count']==m['summary']['cells']
                completed[n]=m
    next_page=min((n for n in batches if n not in completed),default=None)
    next_batch=batches[next_page][0] if next_page else None
    rows=[]
    for p in pages:
        n=int(p['pdf_page']);batch,lo,hi=batches.get(n,('', '', ''))
        route='context_text';stage='planned_context';action='保留全页，录入书目/说明文字；不生成词目编号。';priority='support'
        if n in [1,2,839]:route='cover';stage='catalogued';action='保留来源与页图；无需词汇OCR。';priority='none'
        elif n in [7,14,833]:route='near_blank';stage='catalogued_recheck_if_needed';action='保留透印/近空白页；不按缺页删除，不生成空词目。';priority='none'
        elif n in [24,400,832]:route='divider';stage='catalogued';action='记录章节分隔，不把推算印刷页当作可见页码。';priority='none'
        elif n==8:route='dialect_roster';action='独立录入语言点编号、原名称及记录者，保留不同表异名。'
        elif 9<=n<=13 or 15<=n<=22:route='phonology_matrix';stage='planned_symbol_reference';action='按当前页列标题、28点行切格；从原图建立符号证据，不复核既有人工表。';priority='reference'
        elif n==23:route='tone_reference';stage='planned_symbol_reference';action='录入调值、调形及文字备注；逐点对图后才加入调类配置。';priority='reference'
        elif 25<=n<=31:route='vocabulary_table';stage='pilot_done_review_deferred';action='已有首轮OCR；本轮暂缓既有24词及人工录入结果复核，不重复生成。';priority='deferred'
        elif n in batches:
            route='vocabulary_table';stage='planned';priority='next' if batch==next_batch else ('control_before_scale' if n in controls else 'sequential')
            action='独立读图确认词目列与28点行；切格、OCR、对图检查附标/调值、音系warning、保存页面结果。'
        elif 834<=n<=838:
            route='appendix_mixed';stage='planned';batch='A001';lo=834;hi=838;priority='layout_control' if n in [834,836] else 'appendix'
            action='区块/段落及IPA片段识别；保存列表、例句、注释，不套28行词表或伪造语言点对照。'
        rows.append(dict(pdf_page=n,printed_page=p['printed_page'],printed_page_inferred=p['printed_page_inferred'],page_series=p['page_series'],section=p['section'],route=route,planning_status=stage,priority=priority,batch_id=batch,batch_first_pdf_page=lo,batch_last_pdf_page=hi,expected_dialect_rows=28 if route=='vocabulary_table' else '',headword_columns='inspect_per_page' if route=='vocabulary_table' else '',entry_id_policy='printed_page:03-page_word_ordinal' if route=='vocabulary_table' else 'separate_source_unit_id',quality_flags=p['quality_flags'],action=action))
        m=completed.get(n)
        rows[-1].update(execution_status=m['stage'] if m else 'not_processed_in_this_pipeline',
                        cell_count=m['cell_count'] if m else '',
                        open_issue_count=m['summary']['unresolved_cells'] if m else '',
                        result_manifest=f'data/ocr/pages/p{n:04}/manifest.json' if m else '')
        if m:
            rows[-1].update(planning_status='first_round_delivered_open_issues',priority='review_pending',
                            headword_columns=len(m['words']),action='首轮OCR和agent对图已交付；保留疑点，人工审定未完成。')
    output=ROOT/'data/ocr_page_plan.csv'
    with output.open('w',encoding='utf-8-sig',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    assert [r['pdf_page'] for r in rows]==list(range(1,840))
    assert len(batches)==799 and sum(r['planning_status']=='pilot_done_review_deferred' for r in rows)==7
    assert not any(r['batch_id'] for r in rows if r['pdf_page'] in [24,400,832])
    print(json.dumps(dict(pages=len(rows),planned_table_pages=len(batches),first_round_delivered=len(completed),remaining_table_pages=len(batches)-len(completed),next_batch=next_batch,sequential_table_batches=seq-1,pilot_pages_review_deferred=7,appendix_pages=5,csv_bom=output.read_bytes().startswith(b'\xef\xbb\xbf')),ensure_ascii=False))

if __name__=='__main__':main()
