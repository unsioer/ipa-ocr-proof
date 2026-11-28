# 本地校对台

启动默认从8765开始；端口被占用或不可用时自动尝试8766、8767等。终端显示实际地址，双击CMD或运行PS1会自动打开该地址，无需关闭原有服务。已有网页继续连接原端口；新服务不停止或替换已有服务。

2026-11-19输入归一化扩充：读音框输入/粘贴除既有U+0331→U+0320外，新增 ɚ→ə˞、ʦ→ts、ʨ→tɕ、ʧ→tʃ、ʣ→dz、ʥ→dʑ、ʤ→dʒ（与后处理v13一致）；1字符展开为2字符时光标按展开次数右移，已有人工修订历史保留原编码。

2026-10-28最新约定：改回U+0320（◌̠）。后处理v9统一U+0331→U+0320；输入按钮及声韵组合使用U+0320，读音框输入/粘贴的U+0331自动转换。下文v8反向约定为历史，已失效；已有人工修订历史仍保留原编码。

2026-10-28：后处理v8及输入按钮统一U+0320→U+0331（◌̠→◌̱）；新输入或粘贴到读音框的U+0320自动转为U+0331。原始来源和已有人工修订保留，历史详情仍显示原编码。

## 按需加载（2026-10-26）

本地 HTTP 服务默认只读，可查看历史和导出。正式校对请登录远程协作台。直接打开 HTML 不加载语料。

启动仅读取页码、进度、每组100项的词目索引及当前词目的轻量格子。搜索和过滤在服务端执行；展开来源或历史时才读取单格详情（缓存上限60格），原页图点击定位后才加载。快速切换会取消旧请求；草稿绑定原修订号，过期草稿不能覆盖新修订。服务器启动仍读取完整基础语料，此次主要减少浏览器传输、解析和内存占用。

协作台使用登录账号署名，确认范围是整格。Ctrl+S 保存草稿，Ctrl+Shift+S 确认本格。`/?` 表示人工存疑，已确认的存疑格仍计入进度。

当前读取接口：`/api/bootstrap`、分页筛选的`/api/words`、按词目的`/api/word?word=002-1`、按格详情的`/api/cell?record_id=…`。旧`/api/corpus`、GET `/api/reviews`和`/proof/corpus.js`返回410；完整数据仍可主动导出。保存接口与来源指纹、修订号冲突保护保留。

2026-10-24现有正文2–808的806个词表页、78876格；正文377分隔页不生成词目。672格保留最新人工值，其余逐页OCR仍待人工审定。按页定位可到正文808；裁边格显示布局待核，越线长串可打开完整上下文切片。首轮覆盖齐全不代表全部IPA或边界已经确定。

双击本目录的 `启动校对.cmd` 会重新导入最新人工 CSV，并在浏览器打开本地预览。完成后按 Ctrl+C 关闭。8765 被占用时端口自动顺延，以启动窗口显示的地址为准。

服务在原端口监听前端、Python 服务代码、校对语料和修订日志。后处理代码、人工工作 CSV、音系参考或逐页 OCR 候选变化时，服务先在后台重建网页语料，成功后自动切换。更新失败时继续提供上一版，终端显示原因。已打开的校对页会自动刷新并恢复筛选和选中的格子。有未保存草稿时等到保存后再刷新。

在仓库根目录 PowerShell 运行：

```powershell
& 'D:\Users\unsio\miniconda3\python.exe' -X utf8 scripts/serve_proof.py
```

打开 <http://127.0.0.1:8765/proof/>。关闭终端或按 Ctrl+C 停止。`--port 8766 --reviews tmp/qa-reviews.jsonl` 可隔离测试记录。

直接运行服务器时，会检测已有语料是否早于其生成输入，并在后台更新。`启动校对.ps1` 可在 PowerShell 7 中使用 `& '.\proof\启动校对.ps1'` 运行。

推荐运行本目录的 `启动校对.ps1`：它先重新导入最新工作 CSV（不重跑 OCR），导入失败即停止，再启动服务器。直接运行服务器适用于已经生成最新语料的情况。

人工工作 CSV 的当前值及新 OCR 候选统一显示。点击语言点选择切片，“原页定位”显示对应来源格的多边形。协作时，切换格子会把未保存内容暂存在当前网页，关闭前可先保存草稿。

`data/proof/reviews.jsonl` 保留为迁移前的历史。使用 `--reviews tmp/qa-reviews.jsonl` 启动独立测试时，草稿和整格确认只追加到该测试文件。

来源更新时，旧修订仅作为历史保留：当前默认值恢复为最新来源值，旧“人工确认”状态失效。导出的 `source_conflict` 与 `stale_review`（CSV 为对应旧值/修订号列）明确保留这一情况。再次校对保存会续接原修订链，记录本次实际显示的最新来源旧值。

导出 CSV 为 UTF-8 with BOM。完整 JSONL 含来源、基础值、当前值、最新修订。历史导出含每次旧值、新值及理由。

## 本地接口

- `POST /api/reviews` 在默认本地模式返回 403。隔离测试模式接受 `record_id, base_fingerprint, expected_revision`（初次 null）、`value, note, reviewer, action`（draft/confirm），及 `text_status, diacritic_status, tone_status`。成功返回 201，来源指纹或修订号冲突返回 409。
- `GET /api/export?format=csv|jsonl|history`：当前长表 CSV / 含来源的完整 JSONL / 追加历史。

服务器只绑定 127.0.0.1；静态资源仅限 proof 与 derived 目录。无需安装网页依赖或外部服务。
# 2026-10-24 全部已完成页整合

当前正文2–376（PDF25–399），375页、36,764格；包含672格最新人工工作值、36,092格逐页OCR。正文13页保留GLM-5.3-Flash署名和历史。左栏可按页定位，或筛选人工、OCR词汇、原书独立说明。

第376页两列说明按来源行展示，不绑定调查点；切片/原页高亮、疑点、符号注记和修订均保留。原件、人工工作CSV及既有网页修订不被导入覆盖。直接打开HTML仍为只读快照；启动本地服务才能保存。
# OCR独立快照

当前后处理 `ipa_postprocessing_v7` 新增 `uɯ → ɯ`，目标ɯ的附标不变，仍保留既有带下横线组合规则。只更新候选默认值，已有人工修订优先；当前逐格记录在 `data/postprocessing/ipa_postprocessing_v7/`，下列旧版说明为历史。

当前后处理 `ipa_postprocessing_v6` 新增有条件的 `ɩ → ʅ`（现有韵母CSV未出现ɩ）；不改ɪ、ɿ、ι或i，保留附标和人工修订。当前逐格变更及参考表核查见 `data/postprocessing/ipa_postprocessing_v6/`，下列旧版本为历史说明。

当前后处理版本 `ipa_postprocessing_v5` 新增 `s̠ → ʂ`，不删除后续其他附标；已有规则、来源原串和人工修订均保留。当前逐格报告位于 `data/postprocessing/ipa_postprocessing_v5/`，较早版本说明是历史记录。

当前后处理为 `ipa_postprocessing_v4`，新增有条件的精确串 `u̠ɯ̠ → ɯ̠`：现有音系CSV的韵母栏未收录前者。不会删除其他位置的u或附标，不跨空格合并；已有人工修订优先。规则与来源核查记录在 `data/postprocessing/ipa_postprocessing_v4/`，较早版本说明为历史。

启动时在默认过滤结果中，按词目列表顺序找到首个仍有未确认格的词目，并选中其首个待人工确认格，自动滚到选中项。“人工确认·存疑”已经审核，不再作为待确认；草稿及来源变动使旧确认失效的格子仍待确认。仅在启动时自动定位，后续手动切换和筛选保留正常浏览逻辑。

IPA符号按钮悬停或键盘聚焦时，以独立tooltip显示48px符号预览及名称/码位；按钮本身尺寸不变。移开、点击、滚动或按Esc关闭提示，符号面板内部同样适用。

校对台默认勾选“排除空白格”，按当前读音是否为空/仅含空白字符过滤，不删除数据或原串中的空格。顶部人工核对进度显示有效人工确认格数/范围内总格数及百分比；范围随页面、来源、搜索和空白开关变化，不随校对状态筛选变化，避免只看已确认时显示虚假的100%。`人工确认·存疑`计为已确认；草稿、尚未复核的人工录入及来源指纹冲突均不计为已确认。保存后重新计算，空范围显示0/0及0.00%。

当前为后处理 `ipa_postprocessing_v3`：在v2基础上增加 `ç → ɕ`、`A → ᴀ`、`E → ᴇ`。大小写精确匹配，`o̧` 的组合附标U+0327不变。只改派生默认值，已有人工修订优先。当前记录在 `data/postprocessing/ipa_postprocessing_v3/`，下文旧版本目录保留为历史。仅改规则可用 `scripts/refresh_proof_postprocessing.py` 刷新，人工CSV已变则须完整重建语料。

常用输入条自动补齐声韵表附标，与“附标”面板共用同一份符号清单，包含 `o̧` 的 U+0327 等；悬停显示中文名称、例字与码位。点击只插入附标本身，不插入示范用虚线圆圈或例字。

当前后处理 `ipa_postprocessing_v2` 包含韵母位置 `ɣ → ɤ` 和读音内 `g → ɡ`（U+0261）。所有原串与人工修订仍独立保留；当前逐格记录见 `data/postprocessing/ipa_postprocessing_v2/`，下文仅含ɣ规则的目录为上一版历史。

`/?` 定义为“人工存疑”，输入区有快捷按钮。审核过的格子仍计为人工确认，显示“人工确认·存疑”，可同时在人工确认和人工存疑筛选中找到。保存时另记 `manual_uncertainty`，疑问未解决的字段保持待复核。旧来源中有标记不等于已经审核，原始记录和历史不改。

韵母位置 `ɣ → ɤ` 的后处理默认值单独存于 `postprocessed_value`，原OCR、人工CSV及来源指纹保留；已有网页人工修订始终优先。声母 `ɣ` 不改，无法确定位置时保持原串并报warning。可在“来源候选与历史核查”看到替换前后，逐格记录位于 `data/postprocessing/rhyme_gamma_to_rams_horn_v1/`。重建语料自动应用此规则，不意味着新增人工或附标核验。

IPA输入保留常用声调/附标按钮，并提供“声韵符号…”面板（字母、声母组合、韵母组合、附标）。按光标位置插入，选中文字则替换；组合附标接在基字后。符号取自 `data/excel_csv/音系.csv` 的原编码，相似字形不合并，列入面板不代表已对图审定。`scripts/build_ipa_palette.py` 可单独更新，重建网页语料时也会同步更新。

人工确认采用整格确认，无须选择文字/附标/调值，校对者选填。Ctrl+S 只保存草稿。`/api/server-info` 可查看运行 PID 及整格确认模式。

OCR候选另存于 `data/ocr/snapshots/<内容SHA256>/`，包含 `ocr.jsonl`、UTF-8 BOM `ocr.csv` 与哈希清单；已有快照不会被重写。网页“OCR独立原值”下载这一层，普通CSV导出包含当前校订结果。快照不混入人工工作CSV。新增OCR后运行 `python -X utf8 scripts/freeze_ocr_results.py` 建立新版本，旧版本保留。

确认按钮或 Ctrl+Shift+S 成功后，会按当前筛选和词目顺序往后找到下一条待确认记录，支持跨词目、跨索引组。当前格之后没有待确认记录时停止，前面的待确认格仍可手动筛选进入。保存草稿、保存失败或版本冲突时留在当前格。

AI对图修订独立追加到 `data/proof/ai-revisions.jsonl`，与人工 `reviews.jsonl` 分离。列表可筛选“AI修订记录”，当前值显示AI派生默认值，历史保留旧新值和理由；仍待人工确认。任何有效人工草稿或确认优先于AI，来源或旧值冲突时AI仅作历史证据。重建基础语料不会删除AI日志，HTTP服务启动会重新载入。

## 远程协作模式

首次部署、切换、定时提交和故障恢复见[迁移教程](迁移教程.md)。

目标地址为 `https://enatsu.top/ipa-ocr-proof/`。所有正式校对由同一个协作服务写入服务器本机磁盘上的 SQLite。新库使用默认回滚日志模式。基础语料、AI 修订、OCR 快照和扫描图仍从发布目录读取。

### 数据迁入和账号

在 PowerShell 中从项目根目录运行以下命令。示例数据库位于已忽略的路径。实际服务器通过 `--database` 指向仓库外的单独持久目录，并限制为服务账号和维护账号可访问。

```powershell
$yiProofPython = 'D:\Users\unsio\miniconda3\python.exe'
$yiProofDb = 'data/proof/collaboration.sqlite3'
& $yiProofPython -X utf8 scripts/proof_accounts.py --database $yiProofDb init
& $yiProofPython -X utf8 scripts/proof_accounts.py --database $yiProofDb import-reviews data/proof/reviews.jsonl
& $yiProofPython -X utf8 scripts/proof_accounts.py --database $yiProofDb create Jianheng
& $yiProofPython -X utf8 scripts/proof_accounts.py --database $yiProofDb list
```

从旧版本迁入时，先保存浏览器中的输入并停止旧服务对该日志的写入，再向新库做最终导入。已迁入的历史保留原 `reviewer` 署名、修订号、来源指纹、时间和校对内容。原日志保留备查，同一源文件重跑新增零条。旧确认成为共享结果，历史草稿及仍有效的个人草稿归入 `Jianheng` 账号管理。导入只预留账号，密码由维护者通过 `create Jianheng` 交互设置。若测试库已用旧导入器统一了署名，请用原日志重新向一个新库导入。

后续用 `create 用户名` 开通、`reset-password 用户名` 重置密码、`disable 用户名` 停用、`enable 用户名` 恢复、`list` 查看。密码重置或停用会撤销该账号的现有会话，停用会保留修订、署名和草稿。用 `backup 新文件路径` 执行在线 SQLite 备份；备份含账号、会话和个人草稿，应按运行数据保管。

### 子路径和 HTTPS

```powershell
& $yiProofPython -X utf8 scripts/serve_proof.py --database $yiProofDb --port 18765 --base-path /ipa-ocr-proof --public-origin https://enatsu.top
```

后端固定在 `127.0.0.1:18765` 接收反向代理转发。发布目录应具备 `proof/`、`scripts/`、`data/proof/corpus.jsonl`、清单及需要的快照、`derived/` 扫描图。反向代理终止 TLS，保留原 URI 和请求的 Origin。服务端按配置验证 HTTPS 来源，登录会话 Cookie 限定在子路径，带 Secure、HttpOnly 和 SameSite。网页、图像、查询和导出都经过登录检查。此路径与主站共享浏览器安全来源，主站同源页面和脚本也应可信。

若目标站使用 Nginx，可把限流区放进现有 `http` 块，以下 `location` 放进 **已有的 enatsu.top HTTPS server**。保留主站现有 TLS 与 HTTP 跳转设置。示例的 `proxy_pass` 保留完整子路径。[Nginx 代理路径](https://nginx.org/en/docs/http/ngx_http_proxy_module.html#proxy_pass) · [Nginx 请求限流](https://nginx.org/en/docs/http/ngx_http_limit_req_module.html)

```nginx
# http 块
limit_req_zone $binary_remote_addr zone=yi_proof_login:1m rate=10r/m;

# enatsu.top 已有 HTTPS server 块
location = /ipa-ocr-proof/login {
    client_max_body_size 8k;
    limit_req zone=yi_proof_login burst=8 nodelay;
    limit_req_status 429;
    proxy_pass http://127.0.0.1:18765;
    proxy_set_header Host $host;
    proxy_set_header Origin $http_origin;
    proxy_cache off;
}

location = /ipa-ocr-proof {
    return 308 /ipa-ocr-proof/;
}

location ^~ /ipa-ocr-proof/ {
    client_max_body_size 100k;
    proxy_pass http://127.0.0.1:18765;
    proxy_set_header Host $host;
    proxy_set_header Origin $http_origin;
    proxy_cache off;
}
```

### 协作与导出

- “保存草稿”仅写入当前账号的个人草稿，可用“我的草稿”筛选继续。“确认本格”发布团队共享读音、清除本人的当前草稿并保留历史。之后的个人草稿不会撤销共享确认。
- 两人同改一格、同账号在两个标签页保存，或期间更新语料时，保存会提示冲突。协作页面从词目响应取得 `corpus_version`，保存时发送 `expected_corpus_version`。新版后处理或 AI 修订即使没有改变来源指纹，也会改变语料版本。新存草稿会记录保存时的版本。旧草稿若没有版本，首次继续校对时需比较最新版本。用“比较最新版本”查看默认读音、共享结果和个人草稿，可保留当前输入并明确采用新版本基准。
- “导出 CSV”和“完整数据”读取共享确认及相应的基础数据。“已确认 CSV”只含当前来源指纹有效的共享确认，保留确认的空格和 `/?`。“修订记录”包括共享确认历史及自己的草稿历史，“我的草稿 JSONL”只含自己的当前草稿。“OCR 独立原值”仍取独立快照。共享 CSV 使用 UTF-8 BOM 并对可能被表格软件当作公式的文本加保护，JSONL 保留原串。
- 用 `scripts/export_confirmed.py --database 路径` 可按原交付格式导出非空共享确认、独立 OCR 对照、切片及清单。省略 `--database` 时仍导出本地 JSONL。
- `build_pattern_review_queue.py`、`select_next_pattern_batch.py`、`report_pattern_review.py` 和 `import_pattern_ai_revisions.py` 均要求 `--database 路径`。四个脚本读取共享确认和个人草稿状态，核查产物不输出个人草稿内容。用 `build_delivery_package.py --database 路径` 生成协作交付包时，人工修订层只包含共享确认。

### 定时导出共享确认

在服务器定时任务的独立 Git 工作目录运行同一条导出命令。以下是 PowerShell 示例，替换数据库路径和导出目标即可。

```powershell
& $yiProofPython -X utf8 scripts/export_shared_confirmations.py --database $yiProofDb --output data/proof/shared-confirmations.jsonl
```

导出从一次 SQLite 只读事务按提交顺序读取全部共享确认事件，保留历史修订、共享修订链、原署名、空白确认和 `/?`。输出为 UTF-8 JSONL，逐字节相同时原文件保持原样。定时任务应串行运行，在命令成功且目标文件有 Git 变更时只暂存该文件。账号表、会话、个人草稿和独立 OCR 不进入该文件。恢复完整运行状态使用 `proof_accounts.py backup` 生成的 SQLite 备份。

### 代码和发布数据

用 Git 跟踪可审阅的代码、测试、配置示例和专用共享确认导出。发布时记录已验证的提交或标签及配套语料清单。SQLite、WAL、会话和备份放在持久数据目录。更新代码和语料时可切换发布目录并重启后端，继续使用同一个 SQLite 文件。涉及数据库结构的更新先做在线备份并验证恢复流程。
