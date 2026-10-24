# 正文378–808页连续OCR：新lane交接指令

本文件是用户授权任务的项目工作说明，不是已完成声明。用户要求渐进委派、持续批量处理正文378–808；GLM独占正文13/PDF36。主代理负责总队列、输出检查与汇总，worker只做领取页。

## 环境与来源

Windows，项目E:\Users\unsio\Documents\Code\YiCorpus，Python D:\Users\unsio\miniconda3\python.exe；终端login:false，文本读写显式UTF8，含中文Python源码首行coding:utf-8。CSV统一UTF8 BOM；JSON/JSONL/MD普通UTF8；IPA不NFKC/NFKD，送气U+2018‘。读AGENTS.md、本运行目录的README.md（data/ocr/runs/body378-808/README.md）及一个新近批次短报告。原PDF/XLSX/人工工作CSV绝不改，不git stage/reset/commit，不动共享proof、AGENTS、总计划和别人脚本。不得另开子代理。

## 原子领取

worker的lane名称由主代理给定。只用Python -X utf8 scripts/track_body378_808.py --claim-next LANE --chunks 1 --claim-only，读取assigned的batch/body/pdf范围，四页实际完成后再领下一批。独占锁已通过并发测试。不要直接写queue.json，不运行无claim-only的总汇总。assigned为空则汇报停止；本次会给最大批次数，达到即停止以便轮换，不再claim。目标已有他人产物时停止该页并报告，不能覆盖。

仅写已领的data/ocr/pages/pNNNN、derived/ocr/pNNNN及data/ocr/{batch}*、data/ocr/exports/batch-{batch}*、reports/ocr/{batch}*。可复用scripts/ocr_lane_A.py + finalize_lane_A.py，或ocr_lane_B.py参数化流程，但新工具保存为自己的scripts/ocr_lane_LANE*.py，旧工具只读。勿运行旧脚本默认批次造成覆盖，特别是默认B001_inputs。

## 必须实际多模态

每页实际view_image原PDF嵌图，确认可见印刷页、真实头词/括注/列数及28行关联。真实格线切格，核整页overlay和全部4张七行放大review。逐格初读保存原始TSV；初读落盘后再次实际查看全部review，第二遍检查每格调值、附标、空白、长串、边缘。不得把程序运行、填reviewer或两候选相同当校验。

布局误检只用原图四角和真实线峰修复，禁止等分造行。切片适量留边不裁附标，四角/bbox仍回原图。源空白必须目视确认；难字清晰切片/上下文仍不定，保留[?]+具体原因，不长时间猜。旧式元音/辅音与下横、下点、齿化、鼻化的Unicode未定就needs_review，不按音系补字。213/34/单数字等原印照录；疑调needs_review。汉字注格原貌保留，纯汉字调值not_applicable。上弧等可见但未编码附标独立source_annotations并needs_review。原书括号/或/分号和多读保留，不与agent疑问混同。Windows OCR可不跑，ocr_evidence.status=not_run说明清楚，空OCR不是原书空白。音系规则仅warning，不能当裁定白名单。原书排印疑点另记，不改忠实层。

## 每页兼容数据

manifest含pdf_page/printed_page/words/layout/stage agent_reviewed_with_open_issues/cell_count/summary。cells_initial.jsonl、cells.jsonl、reviews.jsonl、revisions.jsonl、warnings.jsonl、BOM headwords.csv齐全。摘要实算，人工审定0。

每格须兼容已交付C093_096/C121_124等：record_id yndy2016-pNNNN-t01-rXX-cYY；book_entry_id三位印刷页-词列；dialect_id01..28/dialect_name；headword_raw、word_column、page_series body；bbox_image/polygon_image/image_size/bbox_pdf/page_image/crop_path；layout/text/diacritic/tone_status分开，状态verified/needs_review/unreviewed/unreadable/not_applicable；blank_status空source_blank_agent_checked，非空not_blank；agent_candidate；未决transcription_diplomatic null；ocr_raw_by_method中agent_visual_initial、Windows.Media.Ocr/en-US，另ocr_evidence；reviewer以agent:开头且具体标明lane；review_date、review_scope、comparison_sheet、tone_sequence_checked、issues；总status needs_review/agent_checked。原始TSV、逐格reviews和旧新修订/理由独立留档，不伪造更正数量。

主代理检查所有产物的ID/坐标/裁片/BOM，正常批次不要重复造验证脚本或反复重验已过审页。每批md5–10行：范围、计数、重要质量疑点、实际看图范围、Windows状态。每两页发简短实质进展，整批完汇报统计后直接claim下一批。辅助脚本故障一次修不好先报告，别静默卡住20分钟。可读常用规则data/phonology_rules.json和scripts/parse_phonology.py。


## 下部特殊版式
本运行只处理正文378–808/PDF401–831。D系列批次，每次领取一批四页。每页实际确认页脚、列数与28行，不照搬奇偶页模板。遇到独立说明、汉字注释或语法例句，保留原貌及来源位置，不把说明强配给调查点；结构无法兼容时先报告主代理。末页可能是语法项目，不能因为没有词汇读音就漏格。每名worker最多完成2批8页后停止，由主代理轮换。
