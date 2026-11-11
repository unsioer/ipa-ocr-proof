# IPA专用OCR本机评测

固定1043格，人工确定1035格；其余保留但不进入主分母。CPU推理，无微调。原图不改，interior为独立派生裁切实验，非相同输入。模型输出未作人工/附标验证。

| 模型 | 成功 | 阶段 | 确定样本 | NFD CER | 整格一致率 | 字母错 | 附标错 | 调值错 |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| ocr-ipa | 1043/1043 | before | 1035 | 117.00% | 0.00% | 5679 | 7590 | 4961 |
| ocr-ipa | 1043/1043 | after | 1035 | 115.57% | 0.00% | 5641 | 7359 | 4961 |
| idiotikon-ensemble | 1043/1043 | before | 1035 | 99.76% | 0.00% | 5244 | 784 | 4961 |
| idiotikon-ensemble | 1043/1043 | after | 1035 | 99.76% | 0.00% | 5244 | 784 | 4961 |
| ocr-ipa-interior | 1043/1043 | before | 1035 | 104.99% | 0.00% | 5020 | 6256 | 4961 |
| ocr-ipa-interior | 1043/1043 | after | 1035 | 104.17% | 0.00% | 5006 | 6097 | 4961 |
| idiotikon-ensemble-interior | 1043/1043 | before | 1035 | 99.63% | 0.00% | 5233 | 816 | 4961 |
| idiotikon-ensemble-interior | 1043/1043 | after | 1035 | 99.63% | 0.00% | 5233 | 816 | 4961 |
| ocr-ipa-grid | 1043/1043 | before | 1035 | 97.69% | 0.00% | 4519 | 5704 | 4961 |
| ocr-ipa-grid | 1043/1043 | after | 1035 | 97.31% | 0.00% | 4512 | 5613 | 4961 |
| ocr-ipa-grid-long | 1043/1043 | before | 1035 | 96.29% | 0.00% | 4387 | 5576 | 4961 |
| ocr-ipa-grid-long | 1043/1043 | after | 1035 | 96.04% | 0.00% | 4372 | 5506 | 4961 |
| ocr-ipa-binary | 1043/1043 | before | 1035 | 84.25% | 0.00% | 3498 | 4331 | 4961 |
| ocr-ipa-binary | 1043/1043 | after | 1035 | 84.14% | 0.00% | 3495 | 4266 | 4961 |
| idiotikon-ensemble-binary | 1043/1043 | before | 1035 | 88.15% | 0.00% | 4153 | 924 | 4971 |
| idiotikon-ensemble-binary | 1043/1043 | after | 1035 | 82.93% | 0.29% | 4131 | 924 | 4422 |

NFD仅用于评分；不做NFKC。后处理v10包括读音位置ASCII数字转上标及原有A/E转换。字母、附标、调值沿用API实验分类对齐，CER独立计算。字符覆盖按NFD人工参考逐码位对照模型codec，覆盖不代表能正确识别。

OCR-IPA合成训练移除了声调标记，本书扫描/字体/调值存在域差异；不得把论文合成数据成绩当成本书成绩。Calamari为单行识别，原切片格线严重干扰归一化。interior采用固定图像规则裁掉边缘长直线并补白，不读取人工答案，转换位置及图像SHA保留在interior-transformations.json。尚未对全部派生切片作目视裁边校验，多行及汉字附注仍是限制。

八组API共同成功且确定的1025格结果另见下表；准确率CSV还列早期参考人工的pilot与后续独立OCR的later。

| 模型 | 输入 | 确定样本 | 后处理后CER | 后处理后整格一致率 |
|---|---|---:|---:|---:|
| ocr-ipa | 原切片 | 1025 | 115.64% | 0.00% |
| idiotikon-ensemble | 原切片 | 1025 | 99.76% | 0.00% |
| ocr-ipa-interior | 裁边派生图 | 1025 | 104.21% | 0.00% |
| idiotikon-ensemble-interior | 裁边派生图 | 1025 | 99.63% | 0.00% |
| ocr-ipa-grid | 裁边派生图 | 1025 | 97.31% | 0.00% |
| ocr-ipa-grid-long | 裁边派生图 | 1025 | 96.07% | 0.00% |
| ocr-ipa-binary | 二值化裁边 | 1025 | 84.15% | 0.00% |
| idiotikon-ensemble-binary | 二值化裁边 | 1025 | 82.88% | 0.29% |
| deepseek-flash | 原切片/API | 1025 | 12.74% | 32.10% |
| mimo-v2_6-flash | 原切片/API | 1025 | 19.94% | 21.66% |
| mimo-v2_6-pro | 原切片/API | 1025 | 19.64% | 18.24% |
| openai-gpt-6_1-sol-api | 原切片/API | 1025 | 9.98% | 37.27% |
| qfg-gemini-3_8-flash | 原切片/API | 1025 | 9.00% | 49.76% |
| vapi-claude-sonnet-5_5 | 原切片/API | 1025 | 11.25% | 38.24% |
| vapi-gemini-3_8-flash | 原切片/API | 1025 | 9.00% | 49.37% |
| zcode-glm-5_3-flash | 原切片/API | 1025 | 19.50% | 24.20% |

来源： https://github.com/TUM-NLP/ocr-ipa ; https://github.com/Calamari-OCR/calamari_models 。模型文件及原始输出在忽略的data/local_ocr_models、data/local_ocr_benchmarks，来源commit和SHA见evaluation.json。Idiotikon使用实际存在权重的0–4五模型投票，发布包中的5.ckpt.json为无对应权重的残留文件，不计入。初次试跑及失败日志保留；未成功的试跑不计入正式候选。

## 结论与运行限制

当前模型加输入管线尚不可用于本书生产OCR。二值化和裁框有改善，但仍有格线残留；不能把本次低分完全归因于模型能力。English控制图可正常输出hello world等，排除基本加载/解码完全损坏。公开OCR-IPA codec有ASCII 0–9，无上标1–5及ʅ/ɿ/ᴀ/ᴇ；后处理只能统一已有数字、A/E，无法补回漏识或纠正无依据的预测。

这是按现有确认样本开展的适配探索，预处理方案在查看格框和运行表现后逐步增补，未设置独立预处理调参留出集，不应视作随机盲测。所有预处理不读取人工答案。binary为每图Otsu二值化后长线裁边，阈值/bbox/图片SHA见binary-transformations.json；interior/grid/grid-long为较早探索，均保留。

独立环境：Python3.9、Calamari2.3.1、TensorFlow2.15.1、TensorFlow Addons0.22。Addons提示不在其官方支持的TF版本范围，Idiotikon为旧SavedModel也有兼容警告；日志及pip freeze保留。这是本机现有组合的实测，不等于作者推荐环境的复现。原OCR-IPA组完成1043条后，统计内存的Windows句柄代码报错，推理输出完整；后续组已修复该统计代码，原完整输出经审计保留，不伪造该组内存统计。

## 文件与复算

`识别结果.csv`为BOM明细，`准确率.csv`含分类错误与CER S/D/I，`字符覆盖.csv`列codec缺口，`混淆.csv`列常见替换。`provenance-audit.json`为来源字节和覆盖审计，非人工校验。

已有原始输出可用以下命令离线复算：

```powershell
& 'D:/Users/unsio/miniconda3/python.exe' -X utf8 scripts/benchmark_local_ipa.py evaluate
& 'D:/Users/unsio/miniconda3/python.exe' -X utf8 scripts/verify_local_ipa_benchmark.py
```

重新推理须使用新的输出文件名（脚本拒绝覆盖）：

```powershell
& '.venv-ipa-ocr/Scripts/python.exe' -X utf8 scripts/run_calamari_blind.py --selection data/local_ocr_benchmarks/calamari-20261109/binary-selection.json --checkpoint data/local_ocr_models/ocr-ipa/best.ckpt --output data/local_ocr_benchmarks/calamari-20261109/new-ocr-ipa-binary.jsonl
```
