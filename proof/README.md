# 本地校对台

2026-10-24现有正文2–808的806个词表页、78876格；正文377分隔页不生成词目。672格保留最新人工值，其余逐页OCR仍待人工审定。按页定位可到正文808；裁边格显示布局待核，越线长串可打开完整上下文切片。首轮覆盖齐全不代表全部IPA或边界已经确定。

推荐双击本目录的 `启动校对.cmd`：重新导入最新人工 CSV，启动服务后自动打开校对网页。保留该窗口以便保存修订；完成后按 Ctrl+C 关闭。若 8765 端口已被占用，先关闭旧的校对服务。

在仓库根目录 PowerShell 运行：

```powershell
& 'D:\Users\unsio\miniconda3\python.exe' -X utf8 scripts/serve_proof.py
```

打开 <http://127.0.0.1:8765/proof/>。关闭终端或按 Ctrl+C 停止。`--port 8766 --reviews tmp/qa-reviews.jsonl` 可隔离测试记录。

直接运行服务器不会重新导入 CSV；人工工作表更新后，使用启动脚本，或先运行 `scripts/build_proof_corpus.py` 再重启服务器。`启动校对.ps1` 可在 PowerShell 7 中使用 `& '.\proof\启动校对.ps1'` 运行。

推荐运行本目录的 `启动校对.ps1`：它先重新导入最新工作 CSV（不重跑 OCR），导入失败即停止，再启动服务器。直接运行服务器适用于已经生成最新语料的情况。

人工工作 CSV 的当前值及新 OCR 候选统一显示，来源不合并为已审定结果。点击语言点选择切片；“原页定位”显示同一来源格的多边形高亮。切换格子时未保存内容暂存在网页内存，关闭前必须保存。

“保存草稿”及“确认本格人工校对”追加 `data/proof/reviews.jsonl`。后者要求署名并逐项确认文字、附标和调值；确认不替代扫描证据。原始来源、人工 CSV 和基础语料均不被该网页改写。重新生成基础数据后，如来源指纹改变，旧修订保留并提示重新核查。

来源更新时，旧修订仅作为历史保留：当前默认值恢复为最新来源值，旧“人工确认”状态失效。导出的 `source_conflict` 与 `stale_review`（CSV 为对应旧值/修订号列）明确保留这一情况。再次校对保存会续接原修订链，记录本次实际显示的最新来源旧值。

直接打开 `index.html` 是只读快照，不会假称保存。正式保存须使用本地服务器。导出 CSV 为 UTF-8 with BOM；完整 JSONL 含来源、基础值、当前值、最新修订；历史导出含每次旧值、新值及理由。

## 本地接口

- `GET /api/corpus`：基础 records、manifest、按格索引的最新 reviews。
- `GET /api/reviews`：`{events:[...]}` 全部追加事件。
- `POST /api/reviews`：`record_id, base_fingerprint, expected_revision`（初次 null）、`value, note, reviewer, action`（draft/confirm），及 `text_status, diacritic_status, tone_status`。成功 201；来源指纹或修订号不一致返回 409，禁止静默覆盖。
- `GET /api/export?format=csv|jsonl|history`：当前长表 CSV / 含来源的完整 JSONL / 追加历史。

服务器只绑定 127.0.0.1；静态资源仅限 proof 与 derived 目录。无需安装网页依赖或外部服务。
# 2026-10-24 全部已完成页整合

当前正文2–376（PDF25–399），375页、36,764格；包含672格最新人工工作值、36,092格逐页OCR。正文13页保留GLM-5.3-Flash署名和历史。左栏可按页定位，或筛选人工、OCR词汇、原书独立说明。

第376页两列说明按来源行展示，不绑定调查点；切片/原页高亮、疑点、符号注记和修订均保留。原件、人工工作CSV及既有网页修订不被导入覆盖。直接打开HTML仍为只读快照；启动本地服务才能保存。
# OCR独立快照

网页人工修改只追加到 `data/proof/reviews.jsonl`。OCR候选另存于 `data/ocr/snapshots/<内容SHA256>/`，包含 `ocr.jsonl`、UTF-8 BOM `ocr.csv` 与哈希清单；已有快照不会被重写。网页“OCR独立原值”下载这一层，普通CSV导出包含当前校订结果。快照不混入人工工作CSV。新增OCR后运行 `python -X utf8 scripts/freeze_ocr_results.py` 建立新版本，旧版本保留。
