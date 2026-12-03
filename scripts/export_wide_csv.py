"""Export the current dialect-by-word CSV using the proofreading service's rules."""
import argparse
import json
import sys

from proof_accounts import Database
from proof_ai_revisions import attach_ai_revisions
from serve_proof import ROOT, export_wide_csv


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--database', required=True, help='SQLite database path or mysql:database')
    args = parser.parse_args()
    folder = ROOT / 'data/proof'
    fields = (
        'record_id', 'book_entry_id', 'headword_raw', 'record_type', 'dialect_id',
        'dialect_name', 'base_fingerprint', 'base_value', 'postprocessed_value', 'postprocessing',
    )
    records = []
    with (folder / 'corpus.jsonl').open(encoding='utf-8') as source:
        for line in source:
            if line.strip():
                record = json.loads(line)
                records.append({key: record[key] for key in fields if key in record})
    attach_ai_revisions(records, folder / 'ai-revisions.jsonl')
    database = Database(args.database)
    with database.connect(read_only=True) as connection:
        latest = database.current_confirmations(connection)
    sys.stdout.reconfigure(encoding='utf-8-sig', newline='')
    export_wide_csv(sys.stdout, records, latest)


if __name__ == '__main__':
    main()
