# 版本控制范围

## 纳入 Git

- 人工工作 CSV、原始 Excel 的来源 CSV 快照、来源清单/哈希、页序与图像审计、音系规则。
- `data/ocr/pages/pNNNN/` 逐页正式数据、初稿、坐标、状态、核查和修订；其中warning也保留，便于检查本次识别证据。
- 批次原始视觉TSV、独立Windows OCR原串、词头、校对决定和修订。历史转换前投影作为不可丢失的溯源快照保留。
- 人工修订前备份、人工表哈希快照，以及 `data/proof/reviews.jsonl` 网页修订（创建后应纳入版本控制）。
- 运行队列、工作说明、交付报告、紧凑审计结果、附标状态提示。`metadata-status-overrides.jsonl` 是网页导入依赖，保留。
- 脚本、测试、网页源文件和项目说明。各批lane脚本暂保留，包含本批处理/判断步骤，未做代码合并或删减。

## 仅本地保留

- 原PDF/XLSX沿用已有忽略规则；内容哈希和来源CSV保留。Git克隆不包含原件，须另行保管。
- `derived/` 页图、覆盖图、放大图、切片；`tmp/` 检查材料、服务日志和Python缓存。
- 网页 `proof/corpus.js`、`data/proof/corpus.jsonl`/`manifest.json`，以及OCR批次导出、跨页合并副本、运行统计/验证缓存。
- 批次汇总warning、可重建的音系诊断输出、HTML预览和网页截图；逐页warning和人工判断仍受版本控制。

本次仅调整索引和忽略规则，不删除本地文件，不提交commit。已跟踪的生成文件通过 `git rm --cached` 停止跟踪，其他来源文件继续保留。可再生文件不应反向作为唯一编辑入口。

## 重建

在保留原件与本地页图/切片的工作目录中：

```powershell
& 'D:\Users\unsio\miniconda3\python.exe' -X utf8 scripts/track_body021_376.py
& 'D:\Users\unsio\miniconda3\python.exe' -X utf8 scripts/build_proof_corpus.py
```

前者由逐页产物重建正文21–376的独立汇总，后者读取最新人工CSV和已交付OCR页重建网页语料；不会覆盖原始人工工作表和网页修订。双击 `proof/启动校对.cmd` 也会重建网页语料再启动服务。批次导出、音系日志按其原有生成脚本重建。新机器须先准备哈希匹配的原PDF/XLSX及派生图片，不能将缺图误解为没有原书证据。
