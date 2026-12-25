---
name: ai-profile
description: 根据用户和 AI 的真实使用记录，生成 30 项“AI 能力画像”（统一样式的雷达图报告网页 + Markdown 原报告）。当用户说“做一份 AI 能力画像”“评估我用 AI 的能力”“ai-profile”时使用。Builds a 30-item AI capability profile from the user's real AI usage history (radar-chart report page + Markdown). Use when the user asks for an "AI profile" or to assess how well they use AI.
---

# AI 能力画像（v0.7.9）

这个 skill 让你根据自己能看到的使用记录，为用户生成一份诚实、有证据的 AI 能力画像。用户要的是一面镜子，不是一封表扬信。

## 执行步骤

0. **先核对提示词是否完整。** 用户的提示词里提到了“模板编号”（英文提示词里叫 Template number），就先核对编号：能运行 Python 时，执行 `python3 <本 skill 目录>/scripts/build_report.py --check 编号`。编号缺失或核对不通过，立刻停下，告诉用户：“提示词没有复制完整，请回到原帖重新完整复制整段提示词，不要删改。”不要继续评估。提示词里完全没提模板编号的，跳过这一步。核对通过后，脚本会从 GitHub 下载一个小文件来统计使用次数，不发送任何用户数据；连不上网就自动跳过，不用重试，也不影响报告。
1. **完整阅读 `references/instructions.md`**，那里是全部评估规则：基本原则、证据分级、30 项定义和评分标准、AI 使用资历的分档、合并多份报告的方法。
2. **按规则第一步到第四步执行**：先把记录找全（在用户电脑上运行时，查找这台电脑上所有 AI 工具的本机记录，包括已归档的），说明证据基础，统计使用数据，再逐项打分并写总结。数据完整、真实是第一位的，在这个前提下再节省用量：只跳过代码本身，项目的需求和结果必须看；所有数量用脚本统计。抽样不设上限，按规则加读到结论不再变化为止；证据不足的项目要做定向补查。能合并的脚本一次跑完，减少来回。打分前不看以前的画像报告和分数。
3. **按下面“输出报告”一节生成报告**，这一节代替规则文件里的第七步。

报告正文使用用户平时和你交流的语言（例如用户说英文就用英文写），同时附上另一种语言的翻译，见下面“双语正文”。和用户说话也用用户的语言。

本机文件一律只读、只统计，不修改任何文件，不输出具体的项目名、目录名、文件名、人名和个人敏感信息。

## 输出报告

### 1. 生成数据 JSON

按 `references/instructions.md` 第六步和下面的格式，生成一个 JSON 对象，保存为当前目录下的 `ai-profile.json`：

```json
{
  "version": "0.7.9",
  "title": "AI 能力画像",
  "date": "YYYY-MM-DD",
  "tool": "你这个 AI 工具的名称",
  "timezone": "使用的时区（电脑系统时区）",
  "longest_usage_months": 8,
  "summary": ["三到五句大白话总评"],
  "influence": "影响评价的因素，没有就写“未发现”",
  "items": [
    {"no": 1, "score": 7, "grade": "A", "support": "支持证据", "counter": "反面证据或证据边界", "advice": "改进建议"}
  ],
  "strengths": [{"no": 7, "reason": "一句理由"}],
  "priorities": [{"no": 9, "reason": "一句理由", "need_evidence": false}],
  "evidence_basis": {
    "sources": [{"name": "数据来源", "where": "本机或云端", "grade": "A", "status": "读到了什么、多少"}],
    "range": "可见记录的时间范围",
    "sampling": "抽样阅读情况",
    "coverage": "高 / 中 / 低",
    "coverage_reason": "一句理由"
  },
  "usage": [{"label": "对话数量", "value": "数据", "confidence": "高"}],
  "task_types": [{"source": "数据来源", "distribution": "编程开发 50%，文档写作 20%……"}],
  "limitations": ["局限说明，一条一句"],
  "lang": "zh",
  "translation": {
    "lang": "en",
    "title": "AI Profile",
    "summary": ["总评的逐句对应翻译"],
    "influence": "翻译",
    "items": [{"no": 1, "support": "翻译", "counter": "翻译", "advice": "翻译"}],
    "strengths": [{"no": 7, "reason": "翻译"}],
    "priorities": [{"no": 9, "reason": "翻译"}],
    "evidence_basis": {"sources": [{"name": "翻译", "where": "翻译", "status": "翻译"}], "range": "翻译", "sampling": "翻译", "coverage": "High / Medium / Low", "coverage_reason": "翻译"},
    "usage": [{"label": "翻译", "value": "翻译", "confidence": "High"}],
    "task_types": [{"source": "翻译", "distribution": "翻译"}],
    "limitations": ["翻译"]
  },
  "template_id": "用户提示词里的模板编号，原样抄入；提示词里没有编号就删掉这个字段"
}
```

要求：`items` 必须有 30 条，`no` 从 1 到 30；`score` 是 1–10 的整数，证据不足写 `null`；权重、平均分、领域分由页面自动计算，不用填。

**双语正文：** 报告页右上角可以切换中文和英文，界面和 30 项的名称由模板翻译，正文由你翻译。正文用用户平时和你交流的语言写，`lang` 填这种语言的代码（中文 `zh`，英文 `en`）；再把正文完整翻译一遍放进 `translation`：正文是英文就译成中文，其他情况都译成英文。`items` 要翻译全部 30 条，`strengths`、`priorities` 按 `no` 对应，其余列表的顺序和条数与正文一致。只翻译，不增删内容，不改分数和证据等级。

**署名：** 模板自带作者署名和 GitHub 链接，不要删除或修改。用户提示词里有“模板编号”（Template number）的，原样抄进 JSON 的 `template_id` 字段，模板会自动显示对应的署名；没有编号就不填，不要自己编。合并多份报告时，只用本次提示词里的编号。

### 2. 用统一模板生成报告网页

**不要自己设计页面**，一律使用 `assets/report.html` 模板，保证所有人的报告样式一致。

- 能运行 Python 时：

  ```
  python3 <本 skill 目录>/scripts/build_report.py ai-profile.json ai-profile.html
  ```

  脚本会自动写入生成时间，并在文件名里加上日期和当天的序号（例如 `ai-profile-20261225-v01.html`，同一天再跑就是 `v02`），以前的报告不会被覆盖。告诉用户的文件名以脚本打印出来的为准。

  脚本会自己套用模板，**不要打开或阅读 `assets/report.html`**，也不要把生成的网页再读一遍；它很长，读了只会浪费用量。

- 不能运行 Python 时：读取 `assets/report.html`，把其中唯一的一处 `/*__DATA__*/null` 替换成上一步的 JSON 原文（不加引号）。能查到系统时间时，在 JSON 里加上 `"generated_at": "YYYY-MM-DD HH:MM"`，查不到就不加，不要编造时间。文件另存为 `ai-profile-YYYYMMDD-v01.html`，同名文件已经存在就用 `v02`，依次往后；JSON 里的 `"report_no"` 填同样的 `YYYYMMDD-v01`。

页面右上角自带“导出 Markdown”按钮，可以下载或复制带数据块的 Markdown 原报告。

### 3. 告诉用户

用三到五句话说明结论，并告诉用户生成的网页文件（带日期和序号的那个文件名）和 `ai-profile.json` 保存在哪里，双击网页文件就能在浏览器里打开。

### 不能写文件时

如果你所在的环境不能创建文件，就直接输出 Markdown 原报告，最后附上第 1 步的 JSON（用 ```json 包起来），并提醒用户：把整份报告复制下来，用浏览器打开本 skill 里的 `assets/report.html`，点“粘贴报告”，就能看到图文报告。

## 版本

当前版本 0.7.9。更新方法：`npx skills update ai-profile`。
