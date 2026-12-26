# 每周看谁提到了你的品牌 · Weekly brand mentions

2026-12-26 用 [30 道自拟 CRM 问题](questions.csv) 测 HubSpot，分别问豆包未登录网页版、DeepSeek 官方联网接口和 ChatGPT 网页版。运行 `python3 weekly.py --brand HubSpot --max-spend 0.53 --yes`，核对报价再输入 `yes`，这轮 90 项实际合计 **$0.5202**。下周在同一目录运行同一条命令，会按题目和接口自动对照上次结果。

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
- 默认 `--engine doubao,deepseek_api,chatgpt`。只测一家可用 `--engine chatgpt`。测豆包 App 可选 `doubao_app`。完整选项见下方。换端后重新看报价。只对比同一品牌、题目原文和接口。
- 周一开始新一轮。中断后在同一周用原命令继续，不重买已下的单。跨周恢复加 `--round YYYY-MM-DD`，填原目录里的日期。同一周想再做一次独立试验可指定不同且更晚的日期，运行前再核价。
- `weekly/日期/summary.csv` 看各端提及次数和可比题的净变化。`answers.csv` 逐题列出回答、上次和本次提及、引用网址及变化。`failed.csv` 单列任务失败项，原命令加 `--retry-failed` 只给这些项报价，确认后替换对应行。不要删除 `state.json`，否则无法找回订单和上次结果。
- [合成样表](sample.csv) 用虚构回答和零金额展示列的含义。1 表示正文包含品牌写法，忽略大小写，可能误中同名词，推荐与否需读原文。0 表示有正文但未匹配。未回答、拒答、无正文和失败留空，不计入分母。只有 `cited` 算引用，`found` 仅搜到，`unknown` 用途不明。来源缺失、存在用途不明的链接或两轮不可比时，引用变化标为 `N/A`。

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
- Use `--file my.csv --out client-a` for your own UTF-8 CSV with a `prompt` header and one unique question per row. Quote fields containing commas. Replace HubSpot with your brand, separating spellings with commas. Leave the brand out of questions to test spontaneous mentions.
- Pick one or more engines with `--engine doubao,deepseek_api,chatgpt`. The full list appears below. Only identical questions on the same endpoint and for the same brand spellings are compared.
- Weeks start on Monday. Keep the folder and rerun the same command to resume. To finish an earlier round use `--round YYYY-MM-DD` with its folder date. A different later date starts a separate run with its own quote.
- Open `weekly/YYYY-MM-DD/summary.csv` for totals and net change on matched answers, `answers.csv` for the text and links, and `failed.csv` for failed jobs. Append `--retry-failed` to quote and retry only failed items. Keep `state.json` to resume and compare.
- [Synthetic sample](sample.csv) uses fictional answers and zero charges. A 1 indicates a case-insensitive substring match in the answer text. Check the wording for recommendations or name collisions. A 0 requires an answer. Missing text, no answer, refusals and failed items stay blank and are excluded from the denominator. Only `cited` counts. `found` means search only, and `unknown` is unclassified. Citation changes show `N/A` when sources are missing, ambiguous or incomparable.

`--engine` · `doubao`, `doubao_app`, `deepseek_api`, `deepseek` (web), `chatgpt`, `yuanbao` (web), `qwen`, `kimi`, `perplexity`, `gemini`, `google`
