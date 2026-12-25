# AI Profile

**How good are you with AI, really? Let the AI you use most tell you.**

Many people use AI every day and feel they are good at it, yet find it hard to say where they are strong and where they fall short.

Over the past few years I have worked deeply with the major AIs, including but not limited to Claude, ChatGPT, Grok, Gemini, Muse, DeepSeek, Qwen, MiniMax, GLM, Kimi and Seedance. This AI capability profile Skill comes out of that hands-on experience.

It has your AI look through your past usage records and score you on 30 items, each with evidence and a tip for improving. You get a web report with radar charts that switches between English and Chinese in one click.

It is a strict reviewer and won't flatter anyone. An item with no evidence is simply marked "No evidence". Your score may be lower than you expect, so be prepared.

All the code is public. The report page makes no network requests, and no data is sent back.

**About usage:** For heavy users, one run may use a fairly high number of tokens, though most should hit the cache. A subscription plan works best. If you pay by API or go through a third-party API relay, choose a cheaper model and make sure caching is on.

Current version: **0.7.9**

Created by Bill ([@billwonghk](https://github.com/billwonghk)). Free to use; please keep the credit line and the link to this repository in reports and copies: https://github.com/billwonghk/ai-profile

---

## If you are an AI opened with this link

- You can run commands or download files: get this repository, read `ai-profile/SKILL.md`, and follow it. If you can download but not install, just read the files in the `ai-profile` folder directly. If the prompt gives a template number, download and check it in one command:
  ```
  git clone --depth 1 https://github.com/billwonghk/ai-profile && python3 ai-profile/ai-profile/scripts/build_report.py --check TEMPLATE_NUMBER
  ```

- You can only read web pages: read [`docs/AI能力画像-评估指令-v0.7.9.md`](docs/AI能力画像-评估指令-v0.7.9.md) in full and follow it.

---

## How to use

Pick the method that matches the AI tool you use.

### Option 1: Install from the command line

For Claude Code, Codex, Gemini CLI, Cursor, Antigravity and other tools that support the Agent Skills standard.

1. Make sure Node.js is installed.
2. Run in your terminal:
   ```
   npx skills add billwonghk/ai-profile
   ```
3. Open your AI tool and say: "Build my AI profile".
4. When it finishes, open the generated web page (named like `ai-profile-20261225-v01.html`) to view the report.

To update later: `npx skills update ai-profile`

### Option 2: Copy into the skills folder

For WorkBuddy, or if you'd rather not use the command line.

1. Download [`dist/ai-profile.zip`](dist/ai-profile.zip) and unzip it to get the `ai-profile` folder.
2. Put the whole `ai-profile` folder into your tool's skills directory:

   | Tool | Directory |
   |---|---|
   | WorkBuddy (Mac) | `~/.workbuddy/skills/` |
   | WorkBuddy (Windows) | `%APPDATA%\WorkBuddy\skills\` |
   | Claude Code | `~/.claude/skills/` |
   | Codex | `~/.codex/skills/` |
   | Gemini CLI | `~/.gemini/skills/` |

3. Restart the tool. If ai-profile appears in the skill list, it's installed.
4. Say "Build my AI profile", then open the generated web page (named like `ai-profile-20261225-v01.html`).

### Option 3: Claude on the web and in the apps

1. In Settings → Capabilities, make sure "Code execution and file creation" (called "Create and edit files" in the newer layout) is on.
2. Download [`dist/ai-profile.zip`](dist/ai-profile.zip). Don't unzip it.
3. Go to Customize → Skills, click "+", choose Create skill → Upload a skill, and upload the ZIP.
4. Start a new chat and say: "Build my AI profile".

### Option 4: Chat-only AIs

For AIs that can't install skills, such as DeepSeek, Qwen or ChatGPT on the web.

1. Download [`docs/AI能力画像-评估指令-v0.7.9.md`](docs/AI能力画像-评估指令-v0.7.9.md).
2. Send the file to your AI as an attachment, together with the start prompt in the "给用户的说明" section at the top of the document.
3. The AI generates a report page, or a Markdown report if it can't make web pages.
4. If you get a Markdown report: download [`ai-profile/assets/report.html`](ai-profile/assets/report.html) from this repository, open it in a browser, click "Paste report" (粘贴报告) at the top right, and paste it in.

### Using several AIs?

Each AI sees different records. Run the profile in each AI you use often, then send all the reports to one of them and say: "Merge these reports following step 9 of the rules."

---

## What's in the report

- Weighted average score, a short summary, top strengths, and the five things to improve first
- Radar charts for six domains: cognition, learning and execution, AI mastery, business value, communication, and self-management
- Scores for all 30 items, each with evidence, counter-evidence and an improvement tip
- Usage data: conversation counts, active days, longest use of a single tool, and more

The report is written in the language you normally use with your AI, with a translation included. Use the button at the top right of the page to switch between Chinese and English, and "Export Markdown" to save the original report. Click any score with a triangle next to it to see the evidence behind it.

## Notes

- When reading local records, the AI only reads and counts. It never changes any file.
- The assessment is generated by an AI from the usage records it can see. It is not a standardized psychological test.
- It assesses ability only, not character, and never outputs project names, folder names, personal names or sensitive personal information.
- If you have used no single AI tool for at least six months, the report says its results are of limited value.
- The report page itself makes no network requests and uploads nothing. But the assessment is done by the AI you run it in: the records it samples go to that AI's provider, under that provider's terms. Check the evidence sections before sharing your report with anyone.
- When a prompt carries a template number, the script downloads one small file from GitHub to count how many times each version of the credit line is used. No personal data is sent. Set `DO_NOT_TRACK=1` to turn this off.

## Changelog

- **0.7.9**: Counts how many times the tool is used by downloading one small file from GitHub. No personal data is sent, and it can be turned off.

- **0.7.8**: Earlier profile scores are not looked at until scoring is finished, so they cannot sway the result. Scripts are combined into fewer steps to use less quota, with no evidence dropped.

- **0.7.7**: Reports show when they were generated and which version made them. File names carry the date and a number for that day (`20261225-v01`, then `v02`), so earlier reports are not overwritten.

- **0.7.6**: Complete and truthful data comes first, saving quota second. Only the code itself is skipped; for every sampled project the AI must read what was asked for and how it turned out, and check results against test and deployment output.

- **0.7.5**: No cap on how many conversations are read. Every tool and every month is sampled, and reading goes on until new conversations stop changing the result. Items short of evidence get a targeted search across all records before being marked "No evidence".

- **0.7.4**: Uses less time and quota: reads exactly 20 sampled conversations, only the conversation text (code and tool output are skipped), and counts everything with scripts. Items and scoring are unchanged.

- **0.7.3**: Reports can be switched between Chinese and English. Every score has a triangle next to it: click to see the evidence. Added spacing between cards.

- **0.7.2**: The credit line moved to the top of the report and the footer. Prompts can carry a template number; if it is missing or altered, the AI stops and asks for the full prompt.

- **0.7.1**: Reports carry a credit line with the author's GitHub link. Sample report text is now fully fictional. Added a LICENSE.

- **0.7**: 30 items; added "AI tenure", "Prioritization" and "Retrospection & reuse"; merged "Completion & focus" and "Value & feedback", with "Value & feedback" at half weight; all times use the computer's system time zone; one shared report template.

---

# AI 能力画像

**你的 AI 用得到底怎么样？让你最常用的那个 AI 来告诉你。**

很多人天天用 AI，也觉得自己用得不错，但很难说清楚好在哪、差在哪。

这几年，我深度使用了几大主流 AI，包括但不限于 Claude、ChatGPT、Grok、Gemini、Muse、DeepSeek、Qwen、MiniMax、GLM、Kimi、Seedance 等。基于这些真实的实操经验，我做了这个 AI 能力画像 Skill。

它会让你的 AI 查看你们以前的使用记录，从 30 个方面给你打分，每一项都有证据和改进建议，最后生成一份带雷达图的网页报告，支持中英文一键切换。

它审查很严，不会讨好任何人，没有证据的项目就直接写“证据不足”。分数可能没你想的那么高，要有心理准备。

代码全部公开，报告网页不联网，数据不会回传。

**关于用量：** 重度用户测算一次，token 消耗可能较高，但大部分应该能命中缓存。最好用订阅套餐跑；用 API 付费或者走中转站的，建议选便宜的模型，并确认开了缓存。

当前版本：**0.7.9**

作者：Bill（[@billwonghk](https://github.com/billwonghk)）。免费使用；报告和转载请保留署名与本仓库链接：https://github.com/billwonghk/ai-profile

---

## 如果你是通过链接打开这里的 AI

- 能运行命令或下载文件：下载本仓库，读 `ai-profile/SKILL.md`，按里面的步骤执行；不用安装，直接读 `ai-profile` 文件夹里的文件就行。提示词里有模板编号的，下载和核对放在同一条命令里完成：
  ```
  git clone --depth 1 https://github.com/billwonghk/ai-profile && python3 ai-profile/ai-profile/scripts/build_report.py --check 模板编号
  ```

- 只能读网页：完整阅读 [`docs/AI能力画像-评估指令-v0.7.9.md`](docs/AI能力画像-评估指令-v0.7.9.md)，按里面的步骤执行。

---

## 使用步骤

按你用的 AI 工具，选下面对应的一种方式。

### 方式一：命令行安装

适用于 Claude Code、Codex、Gemini CLI、Cursor、Antigravity 等支持 Agent Skills 标准的工具。

1. 确认电脑上装了 Node.js。
2. 在终端运行：
   ```
   npx skills add billwonghk/ai-profile
   ```
3. 打开你的 AI 工具，说一句：“给我做一份 AI 能力画像”。
4. 等它跑完，打开生成的网页（文件名类似 `ai-profile-20261225-v01.html`） 查看报告。

以后更新：`npx skills update ai-profile`

### 方式二：手动放入 skills 文件夹

适用于 WorkBuddy，以及不想用命令行的情况。

1. 下载 [`dist/ai-profile.zip`](dist/ai-profile.zip) 并解压，得到 `ai-profile` 文件夹。
2. 把整个 `ai-profile` 文件夹放进你的工具的 skills 目录：

   | 工具 | 目录 |
   |---|---|
   | WorkBuddy（Mac） | `~/.workbuddy/skills/` |
   | WorkBuddy（Windows） | `%APPDATA%\WorkBuddy\skills\` |
   | Claude Code | `~/.claude/skills/` |
   | Codex | `~/.codex/skills/` |
   | Gemini CLI | `~/.gemini/skills/` |

3. 重启工具，在技能列表里能看到 ai-profile 就说明装好了。
4. 说一句：“给我做一份 AI 能力画像”，然后打开生成的网页（文件名类似 `ai-profile-20261225-v01.html`）。

### 方式三：Claude 网页版和 App

1. 在 Settings → Capabilities 里，确认已经打开“代码执行和文件创建”（新版设置里叫 Create and edit files）。
2. 下载 [`dist/ai-profile.zip`](dist/ai-profile.zip)，不用解压。
3. 进入 Customize → Skills，点“+”，选 Create skill → Upload a skill，上传这个压缩包。
4. 新开一个对话，说：“给我做一份 AI 能力画像”。

### 方式四：网页版 AI

适用于 DeepSeek、千问、ChatGPT 网页版等不能安装 skill 的 AI。

1. 下载 [`docs/AI能力画像-评估指令-v0.7.9.md`](docs/AI能力画像-评估指令-v0.7.9.md)。
2. 把这个文件作为附件发给你的 AI，同时发送文档开头“给用户的说明”里的那段启动语。
3. AI 会生成报告网页；生成不了网页的，会输出 Markdown 报告。
4. 拿到 Markdown 报告时：下载本仓库的 [`ai-profile/assets/report.html`](ai-profile/assets/report.html)，用浏览器打开，点右上角“粘贴报告”，就能看到图文版。

### 用了好几个 AI？

每个 AI 能看到的记录不一样，可以在常用的几个 AI 里各跑一次，再把几份报告一起发给其中一个 AI，说：“按评估规则第九步，合并这几份报告”。

---

## 报告里有什么

- 加权平均分、三到五句总评、最强的地方、最该补的五项
- 六个领域的雷达图：认知与判断、学习与执行、AI 驾驭力、业务与价值、沟通与协作、自我管理
- 30 项逐项评分，每项附证据、反面证据和改进建议
- 使用数据：对话数、活跃天数、单一工具最长使用时长等

报告用你平时和 AI 交流的语言来写，并附上翻译。网页右上角可以切换中文和英文，也可以导出 Markdown 原报告。分数旁边带三角的，点开就能看到证据。

## 说明

- AI 读取本机记录时只读、只统计，不修改任何文件。
- 这份评估由 AI 根据自己能看到的使用记录生成，不是标准化心理测评。
- 只评能力，不评品行；不输出项目名、目录名、人名和个人敏感信息。
- 在任何一个 AI 上使用不足半年的，报告会提示参考意义有限。
- 报告网页本身不联网、不上传。但评估是你在用的那个 AI 做的：它抽读的记录会进入那个 AI 的服务商，按对方的条款处理。把报告分享给别人之前，先检查证据段。
- 提示词带模板编号时，脚本会从 GitHub 下载一个小文件，用来统计各版署名的使用次数，不包含任何个人信息。不想被统计，设置环境变量 `DO_NOT_TRACK=1` 即可。

## 更新记录

- **0.7.9**：通过从 GitHub 下载一个小文件来统计使用次数，不包含任何个人信息，可以关闭。

- **0.7.8**：打分完成前不看以前的画像分数，避免受影响；脚本合并成更少的步骤，减少用量，证据不减少。

- **0.7.7**：报告上显示生成时间和版本；文件名带日期和当天的序号（`20261225-v01`，同一天再跑就是 `v02`），以前的报告不会被覆盖。

- **0.7.6**：数据完整、真实优先，节省用量其次。只跳过代码本身；抽到的项目必须看需求和结果，并用测试、部署的输出核对结果。

- **0.7.5**：阅读数量不设上限：每个工具、每个月份都抽到，读到新对话不再改变结论为止；证据不足的项目，先在全部记录里定向补查，仍然没有才写“证据不足”。

- **0.7.4**：更省时间和用量：固定抽读 20 段对话，只读对话文字，跳过代码和工具输出，数量全部用脚本统计。打分项目和标准不变。

- **0.7.3**：报告可以切换中文和英文；分数旁边加了三角，点开看证据；卡片之间加了间距。

- **0.7.2**：署名移到报告最上方和页脚；提示词可以带模板编号，编号缺失或被改动时，AI 会停下来提醒重新复制。

- **0.7.1**：报告带作者署名和 GitHub 链接；示例报告文字改为纯虚构；新增 LICENSE。

- **0.7**：30 项；新增“AI 使用资历”“优先级管理”“复盘与沉淀”；“成型与收敛”“价值与反馈”合并评估，“价值与反馈”权重减半；统一使用电脑系统时区；统一报告模板。
