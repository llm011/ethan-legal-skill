# 署名与许可

本技能（legal-assistant）是对开源项目 **legal-skills**（作者：杨卫薪律师，微信 ywxlaw；
仓库 https://github.com/cat-xierluo/legal-skills）法律方法论的**重新组织与改写整合**，
将其中分散的 49 个子技能收敛为单一可路由技能。

## 许可

上游 legal-skills 的法律专业部分采用 **CC-BY-NC**（署名—非商业性使用）许可。
本技能沿用该许可：

- ✅ 可自由使用，包括个人、学习、内部办公使用
- ✅ 需保留本署名
- ❌ 不得用于商业目的（如需商用，请联系上游作者授权：微信 ywxlaw）

## 内容来源说明

- `references/` 下的方法论（要件九步法、合同四步审查、专利权利要求解读、商标可注册性等）
  改写自上游对应子技能的方法论文档。
- 8 万行尼斯分类全量语料**未包含**在本技能内；`references/nice-classification-index.md`
  为 45 类一句话精简索引，细类目通过 web_search 查官方现行《区分表》。
  如需全量语料，请另行安装上游 `trademark-assistant`。
- `scripts/court_sms_parse.py` 的平台识别参数参考上游 court-sms 的 sms-patterns。

## 免责

本技能输出为初步研判与工作底稿，**不替代正式律师意见**，不承诺案件结果或注册成功率。
