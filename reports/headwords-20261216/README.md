# 汉语词头筛查 2026-12-16

Codex 按 baseline.txt（发布前 2817 条）通读筛疑，按第一调查点上方表头查看原页 source.png。checks.png 红字标 36 条，big.png 放大部分，check315.png 单独核对。只核表头。编号为正文页和栏号。

|编号|PDF|旧值|原印|VPS|
|---|---|---|---|---|
|315-3|338|铁链（铁制）|铁锤（铁制）|已改|
|145-1|168|芝麻|苎麻|已改|
|715-1|738|辣疼（水人伤口时）|辣疼（水入伤口时）|已改|
|717-3|740|懒|瘸|已改|

457-3 春（春墙）、681-2 蜜（菜种的蜜）与原印一致。未全书逐字对图。
首批 VPS c4acfcb，仅 data/proof/corpus.jsonl 28 行 headword_raw，备份和补丁 /root/ipa-ocr-proof-deployment-backups/head315-ymgnfw68 。SHA256 276b7123d93221997885ce92e4161583f9a4e7f4760e5b69f1346ff5c2498ca8 → a5d4c1124032ecfd96375cf1c90aa032f8da3b2ba60384057defa728e74b9659。逐行比对通过，运行快照含新值，内外 303/401。重建须保留修订。

第二批 VPS c4acfcb，145-1、715-1、717-3 共 84 行，仅改 headword_raw。备份 /root/ipa-ocr-proof-deployment-backups/heads3-p1wbo6ze 。从首批发布值更新至 SHA256 889b567a5c05d639c76fd0379249c80d8c0583e6a4748299edadc6b7738244bb。78876 行比对通过，进程快照四词各 28 点，重启期间公网短暂 502，复测内外均 303/401。本地基础语料未改。
