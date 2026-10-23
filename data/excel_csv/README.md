# Excel 工作 CSV

2026-10-23 更新：用户在词汇表最左侧增加 `编号`，如 `002-1`；词汇表现为 30 列。该列今后按“原书印刷页三位数－页内词目次序”继续生成。送气符号统一为 `‘`（U+2018），独立 h 保留。此次未改数字；19 处数字错误另见 `../pilot/numeric_errors.csv`。

本目录现在是工作层，不能再用 XLSX 原值导出覆盖。完整原始 CSV 快照另存 `../source_csv/`，来源清单及原值回读验证指向该目录。修改前词汇表与送气统一的逐格变更见 `../change_history/`。以下初始导出说明只描述导出时状态。

三份 CSV 均使用 UTF-8 with BOM（文件开头 EF BB BF），可供 Excel 打开。每张工作表导出一份，保留原工作表的全部矩形范围，包括音系表第 1 空行、空单元格、换行、空格、IPA 组合附标及疑问标记。

没有执行 Unicode 规范化或校订；CSV 回读值已逐格与 XLSX 原值比较。源文件哈希、工作表尺寸和 CSV 哈希见 `../source_manifest.json`，单元格地址与原类型见 `../excel_cells.jsonl`。CSV 不保存工作簿样式，原 XLSX 不删除。

本次 OCR 和校订位于 `../pilot/` 与 `../cells.jsonl`、`../revisions.jsonl`，不回写这三份原始参考 CSV。Excel 若另存这些 CSV，需再次检查编码及 Unicode，不要以修改后的文件冒充原始导出快照。
