"""Apply confirmed scan tone differences without overwriting user corrections."""
import argparse
import csv
import datetime
import hashlib
import io
import json
import re
from pathlib import Path

ROOT=Path(__file__).absolute().parents[1]
TONE=re.compile('[¹²³⁴⁵0-9]+')
POSITIONS={'first':0,'second':1,'third':2,'sixth':5,'last':-1}

def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.reader(f))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true',help='缺省只预览；指定后仅应用仍为旧值的已确认数字修订。')
    args=parser.parse_args()
    target=ROOT/'data/excel_csv/词汇表.csv'
    before=target.read_bytes();rows=read_csv(target);original=[r[:] for r in rows]
    assert rows[0][:2]==['编号','词汇']
    rowmap={r[0]:i for i,r in enumerate(rows[1:],1)}
    assert len(rowmap)==len(rows)-1
    colmap={int(re.match(r'\s*(\d+)[.．、]',h).group(1)):i for i,h in enumerate(rows[0][2:],2)}
    with (ROOT/'data/pilot/numeric_errors.csv').open(encoding='utf-8-sig',newline='') as f:issues=list(csv.DictReader(f))
    sources={r['record_id']:r for r in (json.loads(l) for l in (ROOT/'data/cells.jsonl').read_text(encoding='utf-8').splitlines())}
    report=[];changes={}
    for issue in issues:
        ri=rowmap[issue['book_entry_id']];ci=colmap[int(issue['dialect'].split('.')[0])]
        assert rows[ri][1]==issue['headword']
        value=rows[ri][ci];matches=list(TONE.finditer(value));idx=POSITIONS[issue['position']]
        ref=sources[issue['record_id']]['excel_raw'];old_matches=list(TONE.finditer(ref))
        status='conflict';new=value;reason='当前值与已确认旧/新值不同，保留用户值。'
        if len(matches)==len(old_matches) and matches:
            m=matches[idx];current=m.group()
            if current==issue['correct']:
                status='already_correct';reason='用户已修订或此前已应用，跳过。'
            elif current==issue['old']:
                # Check the same syllable's context after authorized aspiration normalization.
                k=idx if idx>=0 else len(matches)+idx
                old_body=ref[old_matches[k-1].end() if k else 0:old_matches[k].start()]
                body=value[matches[k-1].end() if k else 0:m.start()]
                from update_working_csv import normalize_aspiration
                if normalize_aspiration(old_body)==body:
                    new=value[:m.start()]+issue['correct']+value[m.end():]
                    status='applied' if args.apply else 'pending';reason='仍为已确认旧调值，且目标音节上下文一致；仅替换该数字串。'
                    rows[ri][ci]=new;changes[(ri,ci)]=dict(old=value,new=new,span=[m.start(),m.end()],replacement=issue['correct'])
                else:reason='目标音节基字/附标已有不同修改，保留并交人工确认。'
        else:reason='音节调值串数量发生变化，不能按原位置安全回写。'
        report.append(dict(book_entry_id=issue['book_entry_id'],headword=issue['headword'],dialect=issue['dialect'],current_csv_cell=f'{column_name(ci+1)}{ri+1}',position=issue['position'],old_value=value,new_value=new,status=status,reason=reason,record_id=issue['record_id'],crop_path=issue['crop_path']))
    # Verify exact scope: every changed string is solely one known tone span.
    for ri,(oldrow,newrow) in enumerate(zip(original,rows)):
        for ci,(old,new) in enumerate(zip(oldrow,newrow)):
            if old!=new:
                c=changes[(ri,ci)];a,b=c['span']
                assert new==old[:a]+c['replacement']+old[b:]
                assert TONE.sub('',old)==TONE.sub('',new)
    assert target.read_bytes()==before,'工作表在检查期间发生变化，停止回写。'
    summary={s:sum(r['status']==s for r in report) for s in ['already_correct','applied','pending','conflict']}
    if args.apply and changes:
        run=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime('%Y%m%dT%H%M%S%f')
        folder=ROOT/'data/change_history'/f'numeric-{run}';folder.mkdir(parents=True)
        (folder/'vocabulary-before.csv').write_bytes(before)
        with (folder/'decisions.csv').open('w',encoding='utf-8-sig',newline='') as f:
            writer=csv.DictWriter(f,fieldnames=list(report[0]));writer.writeheader();writer.writerows(report)
        stream=io.StringIO(newline='');csv.writer(stream).writerows(rows)
        encoded=stream.getvalue().encode('utf-8-sig')
        target.write_bytes(encoded)
        assert read_csv(target)==rows and target.read_bytes().startswith(b'\xef\xbb\xbf')
        summary.update(backup_folder=folder.relative_to(ROOT).as_posix(),before_sha256=hashlib.sha256(before).hexdigest(),after_sha256=hashlib.sha256(encoded).hexdigest())
        (folder/'summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        (ROOT/'reports/numeric-application.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))

def column_name(n):
    out=''
    while n:n,r=divmod(n-1,26);out=chr(65+r)+out
    return out

if __name__=='__main__':main()
