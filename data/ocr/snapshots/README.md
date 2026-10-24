# 独立OCR快照与版本控制

`current.json` 和各快照的 `manifest.json` 纳入 Git，记录版本、来源文件哈希及输出哈希。

`ocr.jsonl` 与 UTF-8 BOM `ocr.csv` 是本地额外备份，不纳入 Git，文件仍保留在此目录。逐页OCR主数据、初读、疑点与修订记录均纳入 Git；可在对应版本运行 `python -X utf8 scripts/freeze_ocr_results.py` 重建快照。

网页人工修改独立追加到 `data/proof/reviews.jsonl`，该文件不忽略。快照不会吸收网页修改或人工工作CSV。已有快照文件禁止覆盖。
