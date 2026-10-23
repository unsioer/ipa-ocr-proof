"""Preserve user numbering and standardize only aspiration spelling."""
import csv, json, re
from pathlib import Path
from audit_sources import ROOT, DATA, write_csv, sha

ASPIRATION=re.compile(r'(tʂ|tɕ|ts|dʑ|dʐ|dz|[ptkʈ])h')
def normalize_aspiration(value):
    return ASPIRATION.sub(lambda m:m.group(1)+'‘', value)

def main():
    p=DATA/'excel_csv/词汇表.csv'
    rows=list(csv.reader(p.open(encoding='utf-8-sig',newline='')))
    assert rows[0][:2]==['编号','词汇']
    cells=[json.loads(l) for l in (DATA/'cells.jsonl').read_text(encoding='utf-8').splitlines()]
    mapping={c['headword_raw']:f"{c['printed_page']:03}-{c['word_column']}" for c in cells}
    history=DATA/'change_history';history.mkdir(exist_ok=True)
    backup=history/'vocabulary-before-aspiration-20261023.csv'
    if not backup.exists():backup.write_bytes(p.read_bytes())
    changes=[]
    for row in rows[1:]:
        assert row[0]==mapping[row[1]],(row[:2],mapping[row[1]])
        for col in range(2,len(row)):
            old=row[col];new=normalize_aspiration(old)
            if old!=new:
                assert re.findall('[¹²³⁴⁵0-9]+',old)==re.findall('[¹²³⁴⁵0-9]+',new)
                changes.append(dict(book_entry_id=row[0],headword=row[1],dialect=rows[0][col],old=old,new=new,reason='user authorized U+2018 aspiration spelling; independent h preserved'))
                row[col]=new
    write_csv(p,rows)
    if changes:write_csv(history/'aspiration_changes.csv',changes,list(changes[0]))
    errors=[]
    decisions=json.loads((DATA/'pilot/agent_review_decisions.json').read_text(encoding='utf-8'))
    bycoord={c['excel_cell']:c for c in cells}
    for d in decisions['corrections']:
        if d['field']!='tone':continue
        c=bycoord[d['cell']]
        errors.append(dict(book_entry_id=mapping[c['headword_raw']],headword=c['headword_raw'],dialect=c['dialect_excel'],position=d['position'],old=d['old'],correct=d['new'],original_excel_cell=d['cell'],pdf_page=c['pdf_page'],record_id=c['record_id'],note=d['note'],crop_path=c['crop_path']))
    write_csv(DATA/'pilot/numeric_errors.csv',errors,list(errors[0]))
    # Keep the original source export apart from the user-maintained working CSV.
    import openpyxl
    wb=openpyxl.load_workbook(next(ROOT.glob('*.xlsx')),data_only=False)
    manifest=json.loads((DATA/'source_manifest.json').read_text(encoding='utf-8'))
    for s in manifest['excel_sheets']:
        dest=DATA/'source_csv'/f"{s['sheet']}.csv"
        write_csv(dest,[[c.value if c.value is not None else '' for c in row] for row in wb[s['sheet']]])
        s['csv']=dest.relative_to(ROOT).as_posix();s['sha256']=sha(dest)
    (DATA/'source_manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(changed_cells=len(changes),numeric_errors=len(errors),numbered_words=len(mapping)),ensure_ascii=False))

if __name__=='__main__':main()
