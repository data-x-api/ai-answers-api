# 每周看谁提到了你的品牌 · Weekly brand mentions

## 先看两轮离线样例 · Try two offline rounds

在 `examples/` 运行以下命令。默认只在屏幕打印内置的虚构数据，不读 Key、不联网、不写周报。最后一条用模拟接口演示提交后断线，再从原来的 `state.json` 接着取。它会核对两次提交使用同一个幂等键、只报价一次、八份结果各占一行。

From `examples/`, run the commands below. The default demo prints fictional rounds without credentials, network access or saved files. The offline test interrupts submission and resumes from a temporary state file. It checks one quote, the same idempotency key on both attempts and eight distinct samples.

```sh
python3 weekly.py
python3 weekly.py --english
python3 -m unittest test_weekly.Weekly.test_numbered_repeats_survive_resume_and_never_leak_into_quotes
```

| 重复序号 / Repeat | 12-14 | 12-21 | 可读出的变化 / Interpretation |
|---|---|---|---|
| 1 | 未提到，引用 /old | 提到 Acme，引用 /new | 新增 /new，移除 /old · citation changed |
| 2 | 提到 Acme，明确无来源 | 未提到，`cited=null` | 提及减少，引用变化未知 · citation change unknown |
| 3 | 提到 Acme，缺来源表 | 任务失败 | 两轮不可比 · no valid pair |

本轮有效回答 2 份，失败 1 份。两轮可比的 2 份里各提到 1 次，净变化 0。第三份失败不算品牌消失。示例中金额均为 0。The two comparable samples have one mention each week. The failed sample contributes no negative observation.

## 联网使用 · Live requests

2026-12-26 用 [30 道自拟 CRM 问题](questions.csv) 测 HubSpot，分别问豆包未登录网页版、DeepSeek 官方联网接口和 ChatGPT 网页版。运行 `python3 weekly.py --brand HubSpot --max-spend 0.53 --yes`，核对报价再输入 `yes`，这轮 90 项实际合计 **$0.5202**。下周在同一目录运行同一条命令，会按接口、完整参数、题号和重复序号对照上次结果。

## 从零开始

用 Python 3.9 以上，只用标准库。到 [DataXAPI](https://dataxapi.com/zh/signin/?button=gh-ai-weekly) 拿 Key。试用额度 $0.10 可以先测一题三端（本次单题合计 $0.01734），完整一轮需要足够余额，最低充值 $10。以下命令适用于 macOS 的 zsh 和 Bash。

```sh
git clone https://github.com/data-x-api/ai-answers-api.git
cd ai-answers-api/examples
printf 'DataXAPI Key: '
read -rs DATAXAPI_API_KEY
export DATAXAPI_API_KEY
echo
python3 weekly.py --brand HubSpot --max-spend 0.53
python3 weekly.py --brand HubSpot --max-spend 0.53 --yes
```

第一次只报价。第二次会重新报价，输入 `yes` 才下单。整轮含补跑受 `--max-spend` 限制。题目会发送到 DataXAPI 和所选 AI 处理，报价时就要传题，别填客户隐私。品牌匹配、跨周对照和周表都在本机完成，保留本地目录，无需托管任务。

- 换成自己的 UTF-8 CSV，首行是 `prompt`，一题一行，带英文逗号的题用双引号包住。加 `--file my.csv --out client-a`，改 `--brand` 为自己的品牌，多种写法用英文逗号隔开。测试自然提及时，别在题目里写品牌名。
- 默认 `--engine doubao,deepseek_api,chatgpt`。只测一家可用 `--engine chatgpt`。测豆包 App 可选 `doubao_app`。完整选项见下方。换端后重新看报价。加 `--repeat 3` 会为每题每端采样 3 次，默认 1 次，可选 1 到 20 次。50 题 × 3 个端 × 7 次等于计划采样 1,050 次，有效回答可能更少。费用按每个端、附加项和重复次数合计，以当轮报价为准。
- 保持题目顺序。每行题号从 1 开始，同一题每个端的重复序号也从 1 开始。只对照相同品牌、接口、完整参数（含原题）、题号和重复序号。旧记录没有编号时，只有两轮相同接口和参数各出现一次才比较。无法配对的行标为 `unmatched`。
- 周一开始新一轮。中断后在同一周用原命令继续，不重买已下的单。跨周恢复加 `--round YYYY-MM-DD`，填原目录里的日期。同一周想再做一次独立试验可指定不同且更晚的日期，运行前再核价。
- `weekly/日期/summary.csv` 看各端提及次数和可比题的净变化。`answers.csv` 逐题列出回答、上次和本次提及、引用网址及变化。`failed.csv` 单列任务失败项，原命令加 `--retry-failed` 只给这些项报价，确认后替换对应行。不要删除 `state.json`，否则无法找回订单和上次结果。
- 如果后批提交中断，脚本仍会按已保存的任务号取回前批。状态不明时继续使用原幂等键。服务明确拒绝过期报价后，只为该批剩余行重新报价。脚本会把已购金额和新报价上限相加，再核对整轮预算，等你重新输入 `yes` 才下单。
- [旧格式合成样表](sample.csv) 缺少题号、重复序号等列，当前格式以 `python3 weekly.py` 的离线演示为准。1 表示正文包含品牌写法，忽略大小写，可能误中同名词，推荐与否需读原文。0 表示有正文但未匹配。未回答、拒答、无正文和失败留空，不计入分母。没有正文时仍保留已知链接。已引用和用途未知的链接同时出现时，汇总仍计入一次引用未知。只有 `cited` 算引用，`found` 仅搜到，`unknown` 用途不明。表中 `none` 表示来源信息完整且没有明确引用。失败、缺失来源、`cited=null` 或两轮证据不全时，引用变化标为 `unknown`。整组没有有效回答时，汇总提及次数也标为 `unknown`。

## 实际账单 · Recorded charges

2026-12-26 · HubSpot · 30 questions per endpoint · USD

| 接口 / Endpoint | 单价 / Each | 合计 / Charged | 正文提及 / Named |
|---|---:|---:|---:|
| Doubao web, signed out · `doubao.answers.get` | $0.0075 | $0.225 | 27/30 |
| DeepSeek API with search · `deepseek.answers.get` | $0.00768 | $0.2304 | 23/30 |
| ChatGPT web · `chatgpt.answers.get` | $0.00216 | $0.0648 | 28/30 |
| 合计 / Total | | **$0.5202** | 78/90 |

每次回答都可能变化。以上是这套问题的一次记录。Each run can differ. These figures describe one run of this question set.

## Run it in English

To check HubSpot, send the [30 sample CRM questions](questions.csv) to Doubao web (signed out), the DeepSeek API with web search and ChatGPT web. Run `python3 weekly.py --brand HubSpot --max-spend 0.53 --english --yes`, check the quote and type `yes`. The 90 items above cost **$0.5202** on December 26, 2026. Run the same command in the same folder next week to compare answers.

Get a [DataXAPI key](https://dataxapi.com/signin/?button=gh-ai-weekly-en). The $0.10 trial covers a small test such as one question across all three ($0.01734 at these prices). Check your balance before a full run. The minimum top-up is $10. Use Python 3.9+ and the standard library. Run the shell block above through `echo` in Bash or zsh, then run these commands.

```sh
python3 weekly.py --brand HubSpot --max-spend 0.53 --english
python3 weekly.py --brand HubSpot --max-spend 0.53 --english --yes
```

- The first command only quotes. The second gets a fresh quote and waits for you to type `yes`. The cap covers the entire round including retries. DataXAPI processes the questions from the quote step and sends ordered prompts to the selected assistants. Leave sensitive information out. Brand matching, comparison and reports stay on your computer.
- Use `--file my.csv --out client-a` for your own UTF-8 CSV with a `prompt` header and one question per row. Quote fields containing commas. Replace HubSpot with your brand, separating spellings with commas. Leave the brand out of questions to test spontaneous mentions.
- Pick one or more engines with `--engine doubao,deepseek_api,chatgpt`. The full list appears below. Use `--repeat 3` for three samples per question and endpoint (default 1, range 1–20). Repeats count towards the quoted total.
- Keep questions in order. Comparisons require the same brand spellings, endpoint, full parameters, question number and repeat number. Both numbers start at 1. An unnumbered legacy input must be unique in both rounds. Ambiguous rows stay `unmatched`.
- Weeks start on Monday. Keep the folder and rerun the same command to resume. To finish an earlier round use `--round YYYY-MM-DD` with its folder date. A different later date starts a separate run with its own quote.
- Open `weekly/YYYY-MM-DD/summary.csv` for totals and net change on matched answers, `answers.csv` for the text and links, and `failed.csv` for failed jobs. Append `--retry-failed` to quote and retry only failed items. Keep `state.json` to resume and compare.
- If submission stops midway, the script still collects jobs with saved IDs. Uncertain submissions keep the original idempotency key. Only an explicit rejection for an expired quote triggers a fresh quote for those rows. The script checks the amount already spent plus the new cap against the round budget and asks you to type `yes` again.
- The [legacy sample](sample.csv) predates question and repeat numbers. Run `python3 weekly.py --english` offline for the current format. A 1 indicates a case-insensitive substring match in the answer text. Check the wording for recommendations or name collisions. A 0 requires an answer. Missing text, no answer, refusals and failed items stay blank and are excluded from the denominator. Known links remain visible even when text is missing. A mix of cited and unclassified links counts once toward `citation_unknown`. Only `cited` counts. `found` means search only, and `unknown` is unclassified. A complete source list without citations yields `none`. Missing, ambiguous or incomparable sources (including `cited=null`) yield `unknown` for citation changes. The summary also shows `unknown` for mentions when there are no valid answers.

`--engine` · `doubao`, `doubao_app`, `deepseek_api`, `deepseek` (web), `chatgpt`, `yuanbao` (web), `qwen`, `kimi`, `perplexity`, `gemini`, `google`
