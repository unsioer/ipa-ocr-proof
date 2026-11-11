# 多模型API识别与评估

2026-11-09：用户已授权实际调用ZCode GLM-5.3-Flash、DeepSeek Flash及MiMo v2.6 Flash/Pro，HY4暂缓。通过已运行的本机Magpie（127.0.0.1:3425）指定提供方/模型路由，原先“本次未调用”的段落为脚本编写时历史。当前配置支持`workers`（1–8，默认1），并发任务共用追加日志锁，每条响应独立落盘；每请求间隔按worker计算。调用使用导出快照1043格，默认推理导致空回复/截断的探索运行单独保留，关闭推理的DeepSeek/MiMo使用新run目录。多run对比工具为`scripts/compare_ocr_api_runs.py`，核查相同参考、提示和后处理指纹后比较共同成功子集。

同日用户要求增加NFD CER：在NFD码位序列上进行无权重Levenshtein对齐，按(S+D+I)/参考字符总数计算微平均；忽略空格及零宽空格，不做NFKC，不折叠ASCII/上标数字或0320/0331。CER不由基字附标分类错误相加得到；字符错误率越低越好。已启动的调用不改变请求提示或参数，完成后用新评分代码离线重评。

新增来源：用户随后授权v-api Gemini 3.8 Flash、Claude Sonnet 5.5以及清风阁同名Gemini，共7组；HY4暂缓。v-api Gemini需经Magpie原生Gemini协议（auto选择Responses会404）；这是中转协议适配，发给本机仍为OpenAI Chat格式，固定OCR提示不变。协议切换前读取原auto，实验后恢复。两源Gemini均试通none推理档，使用同样参数正式对比；低档探索独立保留。

用户再补充`openai/gpt-6.1-sol`官方OpenAI API源，新增为第8组（独立ID`openai-gpt-6_1-sol-api`）。使用Responses、low推理档，不走`codex/`或`auto/`路由；[官方模型页](https://developers.openai.com/api/docs/models/gpt-6.1-sol)确认图像输入及low档。历史agent候选另作工作流参考组，含多agent/GLM署名和二读复核，前24词曾参考人工录入，不能将其直接称为同一GPT模型的一次API识别。`config/ocr_api.magpie.example.json`汇集8个已验证路由的请求配置，默认仍dry run；不包含密钥。

两源Gemini的`reasoning_effort=none`是请求设置，实际部分响应仍报告reasoning tokens；原始用量按响应保留，不能声称所有上游均完全关闭推理。响应读取新增整次截止时间，超时时保留已收到正文，避免长连接保活无限拖延。探索中断未落盘的在途调用不能被结果日志精确计数，报告的尝试数不等于账单。

Claude部分响应会先解释再给JSON。解析器只接受唯一JSON文本或明确标注的最终JSON；多候选相互冲突且未指定最终答案时继续失败。`scripts/reparse_api_run.py --run-dir ...`可离线重解析，成功恢复追加`event_type=offline_reparse`，不计新增模型调用。若仅修改解析/评分代码需继续原实验，使用`--prepare-resume --csv ... --config ...`：要求原数据、配置、图片、提示与后处理全不变，并逐条重现所有已存请求字节哈希，成功后在manifest中记录旧新client哈希和迁移原因；任何请求不一致即停止。

脚本：`scripts/benchmark_ocr_api.py`，仅用Python标准库。兼容Chat Completions及Responses两种请求格式；供应商和模型必须支持图像输入，参数兼容性由各服务决定。图像以base64 data URL传入，格式参考[OpenAI官方图像输入文档](https://developers.openai.com/api/docs/guides/images-vision?api-mode=chat)。未预设实际可用模型或价格。

## 配置与试跑预览

在项目根目录PowerShell执行：

```powershell
Copy-Item config/ocr_api.example.json config/ocr_api.local.json
```

编辑local文件，填写各模型的`id`（本地代号）、`base_url`（包含/v1，不包含/chat/completions）、`model`、`api_key_env`。不同供应商可分别设置密钥环境变量。配置模板只放占位模型，不代表服务可用。

- `api: chat_completions`调用`/chat/completions`；`api: responses`调用`/responses`。
- `parameters`按模型填写，例如Chat的`max_completion_tokens`或部分兼容服务的`max_tokens`；Responses用`max_output_tokens`。默认不强设temperature，避免不支持该参数的模型报错。
- 默认每请求只尝试一次；提高`max_attempts`会允许再次调用并可能重复计费。失败次数跨重跑累计，成功结果跳过；不自动把坏格式/拒绝/截断当作识别成功。需要重试已用尽次数的失败时新建run目录。
- 模板没有真实密钥。密钥仅从环境变量读取，不写进配置或请求日志；local配置和API运行产物已忽略版本控制。

先检查20格固定种子随机样本，不联网、不读取密钥、不创建结果：

```powershell
& 'D:\Users\unsio\miniconda3\python.exe' -X utf8 scripts/benchmark_ocr_api.py run `
  --csv 'deliverables/人工确认_20261102_091841_951185/已确认词汇.csv' `
  --config config/ocr_api.local.json --run-dir data/api_benchmarks/trial01 --limit 20 --seed 42
```

本次仅完成脚本与本地模拟测试，未调用任何付费API，未上传扫描切片。未来决定调用时，在当前PowerShell会话设置配置中指定的密钥环境变量，然后给上面的命令加`--execute`。20格×模型数即预计来源格请求数；实际请求次数还受重试影响。`--limit 0`选取全部1043格。配置、图片、人工快照、提示词或代码改变时使用新的run目录，不能混入旧实验。

## 保存与断点续跑

每个run保存：

- `manifest.json`：不含密钥的配置、固定提示词、样本/图片哈希、人工CSV哈希、后处理及代码哈希。
- `reference.csv`：本轮选中的人工参考快照，带BOM，仅保存在本地；不会发送给模型。
- `events.jsonl`：每次尝试的状态、请求哈希、耗时、用量、实际返回模型、响应标识、解析后的原串。
- `模型代号/*.response.txt`：响应正文（API错误响应也保留），不会保存Authorization头或请求图像base64；意外回显当前密钥会脱敏。
- `predictions.csv`：每模型逐格原串、后处理串、人工结果、失败状态、修订号、前后逐项编辑错误。
- `evaluation.json/.md`：调用覆盖率、成功样本及共同成功样本的前后准确率，字母/附标/调值错误数和分母。
- `confusions.csv`：分类混淆表。所有CSV为UTF-8 BOM。

相同命令继续运行时跳过成功项；失败项只在尚有尝试次数时重试。同一run用锁文件防止两个写进程；意外中断留下锁时先确认进程已结束，再人工删除该run的`.run.lock`。网络超时可能已在服务端计费；重跑不会保证免重复收费。

## 不联网重新评估

```powershell
& 'D:\Users\unsio\miniconda3\python.exe' -X utf8 scripts/benchmark_ocr_api.py evaluate `
  --run-dir data/api_benchmarks/trial01
```

评估复用现有字母/附标/调值数字对齐口径；NFD只用于比较，不回写原串。排除人工存疑参考但保留明细。失败/未执行不伪造为空串：单列覆盖率，并给出失败计为不正确的端到端整格一致率。模型比较优先使用所有模型共同成功且人工确定的同一批格，不能忽略失败率后直接比较成功样本分数。

新模型只看切片与相同固定提示词，不提供人工答案、旧OCR、词目或调查点名称。人工确认样本仍有原候选审核偏差，不代表全书随机盲测。后处理前才是新模型自身结果，后处理后分数是规则与模型的组合表现。原始OCR、人工历史、网页数据与现有交付文件均不修改。
