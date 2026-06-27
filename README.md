# ethan-legal-skill

[Ethan agent](https://github.com/jsongo) 的「法律专家模式」技能。一个可路由的 `legal-assistant` 技能覆盖法律全流程，切到法律模式时按需安装、即时生效，正常模式零污染。

## 设计目标

把分散的法律子技能**收敛为单一可路由技能**——不堆几十个子 agent。按「任务动词 + 业务条线」路由到对应 playbook：

| 业务条线 | playbook |
|---------|---------|
| 通用法律分析（要件九步法/事实证据/问题树/论证风险） | `references/case-analysis.md` |
| 诉讼（起诉状/判决书/庭审复盘） | `references/litigation.md` |
| 合同审查与起草（三层四步框架） | `references/contract-review.md` |
| 法律文书/服务方案生成 | `references/document-generation.md` |
| 商标（类别规划 + 可注册性初筛） | `references/trademark.md` |
| 专利（7 场景 + 权利要求解读） | `references/patent.md` |
| 代码转发明专利交底书 | `references/code2patent.md` |
| OPC/小微企业常年顾问 | `references/opc-counsel.md` |
| 案件流程（new-case 目录 + 法院短信归档） | `references/case-intake.md` |
| 法律问答提取（脱敏建知识库） | `references/qa-extraction.md` |
| 法条/案例文本格式化 | `references/text-format.md` |
| 法律检索衔接（含 web_search 兜底） | `references/legal-research.md` |
| 法律可视化（Mermaid/drawio） | `references/visualization.md` |

含 8 个交付模板（`templates/`）与 2 个脚本（`scripts/court_sms_parse.py`、`validate_drawio.py`）。

## 安装

Ethan agent 切到「法律专家模式」时会提示一键安装：

```
install_skill(source="llm011/ethan-legal-skill/skills/legal-assistant")
```

技能落到 `~/.ethan/skills/legal-assistant`，标记 `modes: [法律]`，仅在法律模式生效。

## 来源与许可

方法论**改写整合**自 [cat-xierluo/legal-skills](https://github.com/cat-xierluo/legal-skills)（作者：杨卫薪律师，微信 ywxlaw），沿用 **CC-BY-NC**（署名—非商业性使用）。详见 `skills/legal-assistant/ATTRIBUTION.md`。

尼斯分类只保留 45 类精简索引；全量语料请另装上游 `trademark-assistant`。

## 免责

本技能输出为初步研判与工作底稿，**不替代正式律师意见**，不承诺案件结果或注册成功率。
