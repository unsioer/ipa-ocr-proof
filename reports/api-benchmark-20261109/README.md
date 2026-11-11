# 八组API识别实验：交付入口

2026-11-09已完成。每组均测试固定的1043张单格切片，共8344个模型—词格组合，8334个有效候选；Claude剩6格、v-api Gemini剩4格未得到明确完整结果。人工存疑8格不计主指标，八组共同成功且人工确定的样本为1025格。API候选未经新的逐格人工核查，不能当作人工审定数据。

- `实验报告.md`：主结果、失败覆盖率、NFD CER、字母/附标/调值错误，以及历史agent基线和Gemini两来源成对对比。
- `模型识别结果.csv`：8344行，一行一个模型—来源格，含原始识别、v9后处理、人工参考、单格CER、后处理变更及告警、图片/响应路径与哈希。
- `模型准确率.csv`：共同成功/各自成功两种范围，全部/前24词/后续样本三个分组，前后处理两阶段，含CER的S/D/I和分母。
- `模型混淆.csv`：基于共同成功样本的分类混淆表。
- `Gemini来源对比.csv`：两路Gemini共同成功且人工确定的1031格，分母与八组总表不同。
- `调用覆盖.csv`：成功/失败、已记录尝试数、返回用量（缺用量的调用另计），不是精确账单。
- `comparison.json`、`provenance-audit.json`、`provider-routing.json`、`FINALIZED.json`：完整指标、请求/图片/响应校验、无密钥的来源路由元数据、完成清单。
- `completed-five/`：Gemini/GPT API完成前生成的中间对比，最终引用本目录主报告。

人工参考为`deliverables/人工确认_20261102_091841_951185/已确认词汇.csv`，源文件SHA-256为`1fcf91c93e960c6415ee624b302eaad2da41125a905f8ad3db47059302709c56`。只发送固定OCR提示及图片，不发送人工/旧OCR答案、词目或调查点。不同模型推理设置不同，不能解读为等计算预算。

原始响应和全部调用事件保存在下列独立目录（被Git忽略，仍在本机；交付原始实验时须一并带走）：

```text
data/api_benchmarks/glm53flash-low-full-20261109/
data/api_benchmarks/deepseek-flash-none-full-20261109/
data/api_benchmarks/mimo-v26-none-full-20261109/
data/api_benchmarks/vapi-claude55-full-20261109/
data/api_benchmarks/gemini-none-full-20261109/
data/api_benchmarks/openai-gpt61sol-full-20261109/
```

默认推理/低档等探索目录独立保留，带STOPPED说明，不合并进正式成绩。Claude解释文字中的明确JSON答案有22条离线恢复，记录追加留痕；冲突答案不猜选。客户端解析/评分更改后续跑先重现已存请求哈希，迁移记在manifest中；实际模型请求参数未混用。

NFD CER按无权重Levenshtein的(S+D+I)/参考字符总数计算微平均，忽略空白和零宽空格；不做NFKC，不折叠上标数字或0320/0331。分类指标按基字与附着附标对齐；汉字说明计其他文字，上标修饰字母计附标。`1−类别编辑率`因多识可能为负，不能当作概率；优先查看错误数、CER和整格一致率。

`openai-gpt-6_1-sol-api`是经官方OpenAI API源的独立调用，历史agent复核工作流含混合模型/人工参考影响，另列基线，不冒称同一GPT模型的裸API成绩。Gemini第三方源的实际底层模型版本未独立验证；比较的是已记录的同名路由服务。Magpie的v-api Gemini临时协议已恢复原auto；HY4按用户安排暂缓。原书、原始OCR和人工修订未回写。

重算只需运行`scripts/benchmark_ocr_api.py evaluate --run-dir <目录>`及`scripts/compare_ocr_api_runs.py <六个目录> --output <新报告目录>`，无需再次调用API。来源审计工具为`scripts/verify_ocr_api_runs.py`，参数见`--help`。重新调用模型须使用新run目录和`--execute`，配置示例为`config/ocr_api.magpie.example.json`。
