# 工作 CSV 更新

后续更新：用户已修订 5 处数字，剩余 14 处于同日获授权写回，19 条目标调值均已到位、无冲突。详情见 `numeric-application.json` 和 `data/change_history/numeric-20261023T225431137758/`。以下“未改数字”的表述描述此前送气统一那一批，不再是当前状态。

- 保留用户新增的编号列（如 `002-1`），24 词编号与原书页及页内次序核对一致。后续 OCR 用 `book_entry_id` 保存此编号，同时保留 PDF 页格坐标。
- 工作词汇表的 147 个读音格统一了送气拼写：明确声母簇后的 h 改为 `‘`（U+2018），如 p‘、ts‘、tʂ‘、tɕ‘、ndʑ‘、ʈ‘。独立 h、数字、问号及其他附标保持原样。
- 原音系工作 CSV 已使用同一个 U+2018 符号，不需要改动。
- 数字错误共 19 处，见 [numeric_errors.csv](../data/pilot/numeric_errors.csv)，已按用户编号定位。这次未将这些数字修订回写工作 CSV。
- 修改前完整工作词汇表见 `data/change_history/vocabulary-before-aspiration-20261023.csv`；逐格送气变更见 `data/change_history/aspiration_changes.csv`。
- 原始 XLSX 导出快照迁至 `data/source_csv/`，原件、Excel 原串和 OCR 原串均不改。现有 `data/excel_csv/` 为工作层，导出脚本不会覆盖该层。
- 派生长表和图文对照已同步 `book_entry_id` 与送气候选写法。改写送气约定不意味着整格其他疑点已经解决，校验状态仍保留。
- 所有 CSV 继续使用 UTF-8 with BOM。
