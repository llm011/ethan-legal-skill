# legal-assistant 文件索引

按需读取，每个 playbook 自含方法论。用 `skill_read(name="legal-assistant", file="<相对路径>")` 一次读到位。

## references/ — 各场景 playbook

| 文件 | 业务条线 | 内容 |
|------|---------|------|
| `case-analysis.md` | 通用分析 | 要件式九步法、事实证据抽取、问题树识别、论证与风险评估、报告深度控制（核心引擎） |
| `litigation.md` | 诉讼 | 起诉状评估 / 判决书深度抽取 / 庭审笔录复盘，内部·研究·客户三层输出 |
| `contract-review.md` | 合同 | 三层分析 + 四步审查框架，风险清单/修改建议/审查意见书；起草骨架 |
| `document-generation.md` | 文书 | 诉讼方案/咨询报告/非诉方案/建议书/沟通报告/结案汇报，模块化匹配 |
| `trademark.md` | 知产·商标 | 尼斯类别规划 + 可注册性初筛 + 申请材料，风险分级 |
| `patent.md` | 知产·专利 | 7 场景：技术要点/比对/侵权/稳定性/FTO/规避/价值，权利要求解读法 |
| `code2patent.md` | 知产·专利 | 输入成熟度分流 + 代码证据映射 + 技术交底书 + 权利要求布局 → 发明专利初稿 |
| `opc-counsel.md` | 顾问 | 一人公司/小微企业多领域路由，结论+缺口+红线+动作+升级边界 |
| `case-intake.md` | 流程 | new-case 标准化目录（诉讼/咨询/商标/专利）+ 法院短信解析归档 |
| `qa-extraction.md` | 内容 | 从沟通记录提脱敏法律问答对建知识库 |
| `text-format.md` | 内容 | 法条/案例文本规范化 Markdown，去推广 |
| `visualization.md` | 可视化 | 受众路由 → VizSpec → drawio/svg/png 三件套，硬约束 |
| `legal-research.md` | 检索 | 何时必须检索、检索任务结构、元典/智合衔接、无 key 降级到 web_search、旧法误用检查 |

## templates/ — 交付模板

| 文件 | 用途 |
|------|------|
| `simple-consultation-answer.md` | 简版咨询答复 |
| `legal-analysis-report.md` | 通用法律分析报告 |
| `client-summary.md` | 面向非专业客户的说明版 |
| `litigation-proposal.md` | 诉讼服务方案 |
| `consultation-report.md` | 咨询报告（含证据收集清单） |
| `non-litigation-proposal.md` | 非诉服务方案 |
| `contract-review-opinion.md` | 合同审查意见书 |
| `legal-research-query-list.md` | 法律检索任务清单 |

## scripts/ — 关键脚本

| 文件 | 用途 |
|------|------|
| `court_sms_parse.py` | 解析法院短信，提取案号/当事人/送达链接参数 |
| `validate_drawio.py` | 校验生成的 drawio XML 结构 |
