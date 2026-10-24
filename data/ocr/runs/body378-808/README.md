# 正文378–808渐进多模态OCR

用户2026-10-24授权正文378–808，共431页/PDF401–831。沿用已验证逐页格式，以D起止页批次渐进领取，三个lane互斥写入，四页一批、两批后轮换。

先读WORKER.md。使用scripts/track_body378_808.py --claim-next LANE --chunks 1 --claim-only原子领取。主代理独占无claim-only的验证汇总。PROGRESS.md只统计实际检查通过的产物，不是定时器。人工审定始终单列，不将机器覆盖率当正确率。原件/人工CSV/既有产物/暂存状态保留。

裁边例外：PDF764的3格保留原逻辑四角和可见域裁剪多边形，见该页layout_revisions.jsonl及layout_history。重建D738_741后最后运行scripts/clip_p0764_source_polygons.py；不更改IPA/原图/裁片。最终交付前所有worker停止，再运行scripts/sync_ocr_run_status_exports.py --run body378-808检查并同步可再生状态CSV，独立metadata-status-overrides不回写逐页源文件。

最终已交付431/431页，来源及导出检查见delivery-audit.json；235条格内修订、3条定位修订、头词历史分别保留。PDF824/830右外框不可见，56格layout needs_review，仅定位可见扫描域；不能为通过验证改成verified。重建D794_797/D798_801后须执行LC20 caveats，重建D806_808后执行LA16 layout后处理，按各批报告保存的顺序。统一网页已接入全部新页，旧36764格指纹未变；见proof-integration-check.json及reports/proof-integration.md。
