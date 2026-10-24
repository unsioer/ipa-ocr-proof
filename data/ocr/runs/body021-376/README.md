# 正文21–376页连续OCR运行

用户在2026-10-24授权渐进委派，范围正文21–376（PDF44–399），356页。原书页码仍须逐页对图确认，不能仅凭偏移推定标注完成。

## 并发与恢复

- 仅主代理修改本目录queue.json；三条lane一次领互不重叠的四页批次，完成后再渐进接续。
- queue.json记录领取与实际验证页；PROGRESS.md和progress.json是可随时查看的进度。文件是状态检查点，不是脱离当前会话运行的定时器。
- candidates.csv为已通过实际输出检查的候选宽表（UTF-8 BOM）；cells.jsonl含这些格子的原值/候选/疑点/来源坐标。没有完成的页面不会生成空词目充数。
- 代理逐页数据仍在data/ocr/pages/pNNNN，图片在derived/ocr/pNNNN；原始视觉TSV、二读决策、修订、warning和分批报告按C起止页命名。
- 脚本scripts/track_body021_376.py默认只读取已领取页面的正式产物，检查后重建本独立目录中的统计与候选汇总。可重复执行；未完成页面跳过，异常页面记入incomplete_or_invalid，不计完成。
- 领取方式示例：Python -X utf8 scripts/track_body021_376.py --claim C021_024 A。恢复时先读取queue和实际页面manifest，检查已有产物，禁止覆盖他人结果或重复标注已交付页。

## 质量与冲突约束

必须实际查看原页、格线覆盖图和全部七行放大切片，初读后第二遍查调值/附标并保存证据；不得以运行程序或填写reviewer字段替代视觉核对。原书空白须目视确认；难辨字形保留[?]和needs_review。附标与忠实转写、调值、布局分别记状态，人工审定0不能写成已人工校验。

原PDF/XLSX及人工CSV不改，送气用U+2018，IPA不做NFKC/NFKD。音系规则只warning，不按白名单补字/调值。页脚异常、倾斜、淡印和透印须记报告。布局异常只修派生几何，必须重新核实际28行及头词列，不得均分伪造格线。

正文13/PDF36由GLM-5.3处理，独占文件全部跳过；不要改共享proof、全书计划和其他代理脚本。不进行git stage/reset/commit。统一网页聚合后续由单个整合者在各方源文件稳定后执行，本运行目录不写共享网页数据。

检查缓存：已通过页按manifest/cells/reviews/revisions四份文件的SHA-256组合复用既有坐标和图像检查结果；文件变化即重新检查。若只手工改了派生图片，须删除本运行目录validation_cache.json后再检查。汇总刷新不是新增视觉校验。

预组合附标状态复查：汇总时用NFD副本检测鼻化等预组合附标（ç作为独立IPA字母排除），原串不归一化。若worker误标为not_applicable，独立metadata-status-overrides.jsonl记录旧/新状态及候选哈希；仅运行目录的cells.jsonl升为needs_review并保留source_review_status，逐页源文件不改，人工审定不增加。progress.pages仍报告源文件摘要，顶层疑点数包括这些程序状态提示；不将其混入视觉修订数量。diacritic-status-gaps.jsonl为此项检查清单。

2026-10-24 01:38更新：完成各自先前已分配批次后，各lane通过track_body021_376.py --claim-next A或B或C --chunks 1 --claim-only逐批领取，真实完成后再领取。领取操作有独占文件锁，三进程同时领取验证通过。禁止直接改queue.json；主代理独占无claim-only的验证/汇总。刷新进度时会在锁内合并最新领取状态，不覆盖其他lane的新认领。以上替代前文仅主代理领取和每12页等待的旧方式。整个队列仍止于正文376，特殊末页须读CONTROL-OBSERVATIONS.md。

04:40后轮换约定：图像上下文较大，新worker通常每次完成2个四页批次（8页）即停止领取并交接；具体上限由主代理派发消息明确。既有A2/B2/C2当前第三批完成后停止。停止时不得遗留已领取未完成页；不能因附标待核就等人工确认，按状态如实交付。已验证批次不重复处理。
