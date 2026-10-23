# 音系解析与 warning 检查

更新：2026-10-23，用户先修订 5 处数字后，剩余 14 处已获授权落盘，19 条扫描数字差异现已全部解决。重新检查为 354 条词汇 warning、3 条参考表 warning；ASCII_TONE_DIGITS、TONE_LENGTH 不再出现。下文“首次实际结果”为保留的历史结果，不是最新运行统计。最新数字见 `phonology/summary.json`，数字修订摘要见 `numeric-application.json`。

入口：`scripts/parse_phonology.py`，仅使用 Python 标准库。只读工作 CSV，不覆盖词汇、音系、校订或人工状态；不依赖 Excel 应用。

在项目根目录运行：

```powershell
& D:\Users\unsio\miniconda3\python.exe -X utf8 scripts\parse_phonology.py
```

默认读取 `data/excel_csv/词汇表.csv`、`data/excel_csv/音系.csv`、`data/phonology_rules.json`，写入 `reports/phonology/`。支持 `--vocabulary`、`--inventory`、`--rules`、`--output-dir` 指定文件/目录。每次覆盖该输出目录的同名检查结果；需要保留历史时指定新的输出目录。

输出：

- [warnings.log](phonology/warnings.log)：UTF-8 文本日志，每条以 WARNING 开头，含规则代码、词目编号、词目、语言点编号、当前工作 CSV 坐标、原串及说明。
- [warnings.csv](phonology/warnings.csv)：UTF-8 with BOM；含结构化定位、问题范围、原串、扫描页格和裁片路径。语言点和来源格不靠名称猜测匹配。
- [warnings.jsonl](phonology/warnings.jsonl)：同一批词汇 warning 的完整结构化记录。
- [parsed.jsonl](phonology/parsed.jsonl)：每个来源格一条；保留 raw、音节、附标字素簇、原调值与派生数字、全部声韵切分候选、多读分支、括号层级和注释。span 是原串的零起始 Unicode 码位半开区间，不是字节/字素位置。
- [inventory.jsonl](phonology/inventory.jsonl)、[inventory_warnings.jsonl](phonology/inventory_warnings.jsonl)：逐符号音系参考来源和参考表自身异常。
- [summary.json](phonology/summary.json)：输入哈希、统计与运行状态。仅 `run_status=complete` 表示本次成功完成；失败时不能把目录内之前的解析文件当作本次结果。

## 解析原则

1. 用音系表明确的列分界导入声母/韵母：当前声母到 `lɡ` 列，之后是韵母。读取每个语言点的实际单元格内容，而不是把列标题当作该点已有音位。同格并列符号按空白分项，附标留在基字上；如 `(ɦ)` 保留来源中的可选标记。
2. 根据上标调值分隔连续音节。匹配所有完整“声母＋韵母”组合，允许零声母，送气符号使用 `‘`。存在多个完整切分时输出所有候选并告警，不强制取最长声母。
3. 多读的“或”、分号等保留分支编号；括号内的另一个读音继续解析，汉字说明和星号单独存注释；括号不配对告警。不自动把同一串中的局部多读展开成全词变体。
4. 本点参考不匹配时，跨点总表只作诊断，不能据此补写或修改该点音值。成音节辅音可作结构扩展，但未在本点韵母表见到时仍告警。
5. 不做 NFKC，不合并 ε/ɛ、ȵ/ɲ、ᴀ/ɑ/a，不删除附标/问号/零宽字符，不自动改普通数字或送气写法。去附标后的匹配仅保存在诊断说明，原串不变。

## 检查项目

| 代码 | 含义 |
| --- | --- |
| ASCII_TONE_DIGITS / TONE_LENGTH / TONE_DIGIT_RANGE | 普通数字调值、位数异常、超出配置数字范围 |
| TONE_NOT_IN_REFERENCE | 只有显式配置该点调类后才检查的调值未收录警告 |
| MISSING_TONE / TONE_WITHOUT_SEGMENT | 片段缺调、调值前缺音段 |
| ORPHAN_DIACRITIC / DIACRITIC_REFERENCE_MISMATCH | 附标缺前接基字，或去附标才匹配参考；不删除附标 |
| UNCERTAINTY_MARKER / INVISIBLE_CHARACTER | 原有问号或零宽/控制字符 |
| LEGACY_ASPIRATION_H / ASPIRATION_SPELLING | 旧式送气 h 或不同撇号写法；独立声母 h 不告此警 |
| UNRESOLVED_SYLLABLE / AMBIGUOUS_ANALYSIS | 无完整声韵切分，或有多种完整切分 |
| ONSET_NOT_IN_DIALECT / RHYME_NOT_IN_DIALECT / NO_LOCAL_ANALYSIS | 本点声韵参考不足，跨点参考只能提示候选 |
| REFERENCE_EXTENSION | 成音节辅音结构扩展，尚非本点已审定韵母 |
| UNBALANCED_BRACKET | 括号不配对 |
| BOOK_ID_FORMAT / DUPLICATE_BOOK_ID | 用户规定的原书页码编号格式异常或重复 |
| MISSING_DIALECT_REFERENCE / REFERENCE_COLUMN_MISMATCH | 缺语言点参考，或参考表声母格与列标题不同 |

当前规则只检查调值由 1–5 组成、长度为 2 或 3；`tone_inventory_by_dialect` 为空，**尚未检查各点调类清单**。待 PDF 声调表逐点录入并对图确认后，可在配置中按 `"01": ["55", "33", "21"]` 这样的形式补入；这是配置格式示例，不能直接视为该点完整调类。变调仍需人工判断。

`33` 误录为 `21` 等仍符合结构的数字错误不能靠此规则确认；已有 19 处扫描比对数字差异继续见 `data/pilot/numeric_errors.csv`。不应把“没有 warning”当作扫描一致或 IPA 已校验。

## 首次实际结果（2026-10-23）

- 共 672 格，623 格非空；切出 1711 个带调音节。
- 187 格产生 356 条词汇 warning；436 格为 `parsed_reference_only`，49 空格为 `empty_unknown`。
- 参考表另外有 3 条列格差异：巍山 AF18 的 `ʈ` 位于 `ʈ‘` 列、元谋 F24 的 `b‘` 位于 `mb‘` 列、南涧 Q30 的 `ʂ` 位于 `ndz‘` 列。脚本不决定哪一方正确。
- 捕获昆明“天神”的 `ne3`、永胜它六“天河”的 U+200B 零宽字符、全部 7 格原有问号；永仁“风”末尾 `i` 未带调，也单列 warning。
- 共 359 条 WARNING 文本日志，与 356 条词汇记录及 3 条参考表记录核对一致。输入文件哈希保持不变。
- 13 项测试通过：连续音节/送气、独立 h、组合附标保留、附标异常不删改、成音节鼻音扩展、ASCII 调值、括号/孤立附标、多读/注释、歧义、跨点参考、可选调类规则、空白/零宽/问号，以及 CLI 日志/退出码/CSV BOM/输入不变性。

默认有 warning 仍返回 0，便于后续人工审阅；加 `--fail-on-warning` 后，有 warning 返回 1，输入/规则错误返回 2。测试命令：

```powershell
& D:\Users\unsio\miniconda3\python.exe -X utf8 -m unittest discover -s tests -p test_parse_phonology.py -v
```
