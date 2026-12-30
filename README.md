# AI 回答采集接口（AI answers API）：查品牌有没有被豆包、DeepSeek、元宝、千问、ChatGPT 推荐，引用了哪些网页

简体中文 | [English](README.en.md)

把一个问题发给豆包、DeepSeek、元宝、千问、ChatGPT、Perplexity、Google AI 概览等，拿回用户看到的完整回答和它引用的网页，用来做品牌监测和 GEO。53 个接口，一把 [DataXAPI](https://dataxapi.com/zh/?ref=gh-ai-answers-api) Key 都能调，按次付费，$0.00156 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：注册送 $0.10 试用，在这里最多 64 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-ai-answers-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-ai-answers-api) · [一条命令接进 AI](#让-ai-直接用一条命令接好)。最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 能用来做什么

| 想做的事 | 用哪个接口 | 价格 | 教程 |
|---|---|---|---|
| 看豆包怎么回答一个问题、引用了谁 | [`doubao.answers.get`](https://dataxapi.com/zh/apis/doubao/answers/get/?ref=gh-ai-answers-api) | $0.0075 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/is-my-brand-recommended-by-ai.md) |
| 看 DeepSeek 网页版的回答和来源 | [`deepseek.web.answers.get`](https://dataxapi.com/zh/apis/deepseek/web/answers/get/?ref=gh-ai-answers-api) | $0.02292 起，选项全开一次最多 $0.06876 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/read-the-pages-ai-assistants-cite.md) |
| 看腾讯元宝的回答和来源 | [`yuanbao.answers.get`](https://dataxapi.com/zh/apis/yuanbao/answers/get/?ref=gh-ai-answers-api) | $0.02292 起，选项全开一次最多 $0.06876 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/guides/check-brand-in-ai-answers-weekly.md) |
| 看千问的回答和来源 | [`qwen.answers.get`](https://dataxapi.com/zh/apis/qwen/answers/get/?ref=gh-ai-answers-api) | $0.0075 一次 |  |
| 看 ChatGPT 的回答和引用 | [`chatgpt.answers.get`](https://dataxapi.com/zh/apis/chatgpt/answers/get/?ref=gh-ai-answers-api) | $0.00216 一次 |  |
| 看 Google AI 概览 | [`google_search.ai_overviews.get`](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/?ref=gh-ai-answers-api) | $0.00192 一次 | [看教程](https://github.com/data-x-api/dataxapi/blob/main/docs/zh/answers/google-ai-overviews-api.md) |

## 让 AI 直接用：一条命令接好

WorkBuddy、Claude Code、Codex、Cursor 都能这样接。[先注册](https://dataxapi.com/zh/signin/?button=gh-ai-answers-api)（免费试用，不用绑卡），电脑装好 Node.js 20 以上，把要接的客户端打开过一次再退出，然后在终端运行：

```bash
npx -y dataxapi@latest connect
```

核对浏览器里的验证码，点同意就接好了，不用复制 Key。它先备份原来的配置，只加 DataXAPI 这一项；想撤销，末尾加 `--undo`。重开客户端，直接说：

> 把“适合小团队的 CRM 有哪些”问一遍豆包和 ChatGPT，看有没有提到我们，引用了哪些网站

查接口和价格免费，可以让它先报价再取。别的客户端看[手动配置](#接进-aimcp)。

## 快速开始

1. [注册拿 Key](https://dataxapi.com/zh/signin/?button=gh-ai-answers-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 先报价，免费，回一个 `quote_ref`；提交、等结果由下面的脚本代办：

```bash
# 豆包网页版回答（未登录）：只报价，不扣费
curl "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"doubao.answers.get","params":{"prompt":"中小企业用什么CRM系统好？"}}]}'
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [weekly.py](examples/weekly.py) | 用 HubSpot 测 30 道题，三端实扣 $0.5202。核价后加 `--yes` 确认，下周原命令看变化。[题表、结果样表和账单](examples/weekly.md) | `cd examples && python3 weekly.py --brand HubSpot --max-spend 0.53` |
| [brand_check.py](examples/brand_check.py) | 一批问题问几家 AI，看回答里有没有提到你的品牌、引用了哪些网站，存成 CSV | `cd examples && python3 brand_check.py --brand DataXAPI --engine doubao,chatgpt '小红书数据 API 哪家好'` |

## 真实返回长什么样

`brand_check.py` 在 2026-12-23 跑的一次：问“中小企业用什么CRM系统好？”，看有没有提到“纷享销客”，三个回答一共 $0.03258。

| AI | 有没有提到 | 引用情况 | 网站（前四个） |
|---|---|---|---|
| 豆包（网页版，未登录） | 提到了 | 24 个来源，没标明是否引用 | geekflare.com、blog.hubspot.com、resources.rework.com、saascrmreview.com |
| ChatGPT 网页版 | 没提到 | 引用 10 个网页 | hubspot.com、zoho.com、pipedrive.com、freshworks.com |
| DeepSeek 网页版 | 提到了 | 引用 10 个网页 | pcmag.com、uk.pcmag.com、app.xiaomi.com、wap.seeyon.com |

同一题再问一次结果可能不同。完整表格里还有每个回答的全文。

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 全部 53 个接口

### 豆包

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get/?ref=gh-ai-answers-api) | 取没登录时网页版豆包给出的回答和引用网页，价格是登录版的三分之一左右，适合大批量看趋势。 | $0.0075 一次 | `doubao.answers.get` |
| [豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get/?ref=gh-ai-answers-api) | 把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02292 起，选项全开一次最多 $0.06876 | `doubao.web.answers.get` |
| [豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get/?ref=gh-ai-answers-api) | 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02292 起，选项全开一次最多 $0.06876 | `doubao.app.answers.get` |

### DeepSeek

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get/?ref=gh-ai-answers-api) | 取回网页版 DeepSeek 的回答、引用网页和摘要，有推理过程时一并返回。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.02292 起，选项全开一次最多 $0.06876 | `deepseek.web.answers.get` |
| [DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get/?ref=gh-ai-answers-api) | 让 DeepSeek 联网回答一个问题，走官方接口，通常十秒内返回正文和来源，可按广州、成都检索。 | $0.00768 一次 | `deepseek.answers.get` |
| [DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get/?ref=gh-ai-answers-api) | 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02652 起，选项全开一次最多 $0.07236 | `deepseek.app.answers.get` |

### 元宝

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [元宝网页版回答与引用](https://dataxapi.com/zh/apis/yuanbao/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版腾讯元宝，取回回答全文、引用的公众号文章和网页。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.02292 起，选项全开一次最多 $0.06876 | `yuanbao.answers.get` |
| [元宝 App 回答与引用](https://dataxapi.com/zh/apis/yuanbao/app/answers/get/?ref=gh-ai-answers-api) | 把问题发给腾讯元宝的手机 App 端，取回回答全文、引用的公众号文章和网页。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02292 起，选项全开一次最多 $0.06876 | `yuanbao.app.answers.get` |

### 千问

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [千问网页版回答与引用](https://dataxapi.com/zh/apis/qwen/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版千问，取回回答全文、引用网页和搜索词。 | $0.0075 一次 | `qwen.answers.get` |
| [千问 App 回答与引用](https://dataxapi.com/zh/apis/qwen/app/answers/get/?ref=gh-ai-answers-api) | 把问题发给千问的手机 App 端，取回用户看到的回答全文和引用的网页。可选整屏截图或仅提到品牌时截图。用登录账号采集，回答可能受账号习惯影响。 | $0.02292 起，选项全开一次最多 $0.04584 | `qwen.app.answers.get` |
| [千问网页版回答与截图](https://dataxapi.com/zh/apis/qwen/web/answers/get/?ref=gh-ai-answers-api) | 查看指定省份的千问网页回答、检索词和引用来源。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。 | $0.02292 起，选项全开一次最多 $0.06876 | `qwen.web.answers.get` |
| [千问购物问答与商品卡](https://dataxapi.com/zh/apis/qwen/shopping/get/?ref=gh-ai-answers-api) | 按问题取千问完整导购回答和实际推荐的商品卡，含商品编号、店名、标价、销量展示值和原始顺位。 | $0.06 一次 | `qwen.shopping.get` |

### ChatGPT

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [ChatGPT 网页版回答与引用](https://dataxapi.com/zh/apis/chatgpt/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版 ChatGPT，取回用户看到的回答全文、引用的网页和它搜过的词。可选国家。 | $0.00216 一次 | `chatgpt.answers.get` |
| [ChatGPT 手机网页版回答（完整档）](https://dataxapi.com/zh/apis/chatgpt/full/answers/get/?ref=gh-ai-answers-api) | 取手机上打开的网页版 ChatGPT 对一个问题的回答全文、引用网页和搜索词。可选国家、美国州、整屏截图。 | $0.0027 起，选项全开一次最多 $0.0033 | `chatgpt.full.answers.get` |

### Perplexity、Gemini、Grok、Claude、Copilot、Meta AI

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [Gemini 网页版回答与引用](https://dataxapi.com/zh/apis/gemini/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版 Gemini，取回回答全文和它引用的网页。可选国家、美国州、整屏截图。 | $0.0027 起，选项全开一次最多 $0.0033 | `gemini.answers.get` |
| [Perplexity 网页版回答与引用](https://dataxapi.com/zh/apis/perplexity/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版 Perplexity，取回回答全文和它列出的每一个来源网址。可选国家、整屏截图。用登录账号采集，回答可能受账号习惯影响。 | $0.00384 起，选项全开一次最多 $0.00444 | `perplexity.answers.get` |
| [微软 Copilot 回答与引用](https://dataxapi.com/zh/apis/copilot/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版 Copilot，取回回答全文和引用的网页。可选国家。 | $0.00498 一次 | `copilot.answers.get` |
| [Claude 联网回答](https://dataxapi.com/zh/apis/claude/answers/get/?ref=gh-ai-answers-api) | 让 Claude 联网回答一个问题，走官方接口，通常十秒内返回正文、引用网页和它搜过的词。 | $0.02268 一次 | `claude.answers.get` |
| [Perplexity Sonar 接口回答](https://dataxapi.com/zh/apis/perplexity/api/answers/get/?ref=gh-ai-answers-api) | 用 Perplexity 官方 Sonar 接口联网回答一个问题，几秒内返回正文和来源，可以和网页版对照。 | $0.01104 一次 | `perplexity.api.answers.get` |
| [Meta AI 回答与引用](https://dataxapi.com/zh/apis/meta_ai/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版 Meta AI，取回回答全文和引用的网页，看 Facebook、Instagram 背后那个助手怎么说你。 | $0.0045 一次 | `meta_ai.answers.get` |
| [Grok 网页版回答与来源](https://dataxapi.com/zh/apis/grok/answers/get/?ref=gh-ai-answers-api) | 查看 Grok 用了哪些检索词、列了哪些来源，连同回答全文和推荐追问一起取回。可选国家、整屏截图。 | $0.00522 起，选项全开一次最多 $0.00582 | `grok.answers.get` |
| [Claude 网页版回答与来源](https://dataxapi.com/zh/apis/claude/web/answers/get/?ref=gh-ai-answers-api) | 取回网页版 Claude 的回答全文，联网时一并给出来源。可选国家。 | $0.00936 一次 | `claude.web.answers.get` |
| [Meta AI 网页版回答（完整档）](https://dataxapi.com/zh/apis/meta_ai/full/answers/get/?ref=gh-ai-answers-api) | 查看 Meta AI 在当地给出的回答和引用，出现门店时一并取回地址和评分。可选国家、美国州、整屏截图。 | $0.0045 起，选项全开一次最多 $0.0051 | `meta_ai.full.answers.get` |

### Google、必应、百度、Naver 的 AI 搜索

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [Google AI 概览（AI Overviews）](https://dataxapi.com/zh/apis/google_search/ai_overviews/get/?ref=gh-ai-answers-api) | 查一个搜索词在 Google 上有没有出现 AI 概览，取回概览全文和它引用的网页。可选国家、美国州、城市。 | $0.00192 一次 | `google_search.ai_overviews.get` |
| [百度 AI 搜索回答](https://dataxapi.com/zh/apis/baidu/answers/get/?ref=gh-ai-answers-api) | 把问题交给百度 AI 搜索，取回回答全文和引用的网页，看百度用户搜这个问题时先读到什么。 | $0.0075 一次 | `baidu.answers.get` |
| [Google AI 模式回答（AI Mode）](https://dataxapi.com/zh/apis/google_search/ai_mode/get/?ref=gh-ai-answers-api) | 把问题交给 Google 的 AI Mode，取回回答全文和它引用的网页。可选国家、美国州、城市、整屏截图。 | $0.00372 起，选项全开一次最多 $0.00432 | `google_search.ai_mode.get` |
| [必应 Copilot 搜索回答](https://dataxapi.com/zh/apis/bing/copilot_search/get/?ref=gh-ai-answers-api) | 取必应搜索里 Copilot 对一个问题的回答和引用网页，是必应用户最先看到的 AI 答案。 | $0.00156 一次 | `bing.copilot_search.get` |
| [Naver AI 简报](https://dataxapi.com/zh/apis/naver/ai_briefing/get/?ref=gh-ai-answers-api) | 取韩国 Naver 搜索结果顶部 AI 简报的全文和引用网页。 | $0.00252 一次 | `naver.ai_briefing.get` |
| [Naver AI Tab 回答](https://dataxapi.com/zh/apis/naver/ai_tab/get/?ref=gh-ai-answers-api) | 把问题交给韩国 Naver 的 AI Tab，取回回答全文和引用的网页。 | $0.00252 一次 | `naver.ai_tab.get` |
| [Google AI 概览（完整档）](https://dataxapi.com/zh/apis/google_search/full/ai_overviews/get/?ref=gh-ai-answers-api) | 取 Google 美国搜索里 AI 概览展开后的全文和全部引用，问题最长 2,000 个字符。 | $0.00564 一次 | `google_search.full.ai_overviews.get` |
| [必应 Copilot 搜索回答（完整档）](https://dataxapi.com/zh/apis/bing/full/copilot_search/get/?ref=gh-ai-answers-api) | 取必应 Copilot 搜索的完整回答和全部引用。可选国家、美国州、整屏截图。 | $0.00564 起，选项全开一次最多 $0.00624 | `bing.full.copilot_search.get` |
| [Naver AI 简报（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_briefing/get/?ref=gh-ai-answers-api) | 取韩国 Naver AI 简报展开后的全文和全部引用，问题最长 2,000 个字符。 | $0.00564 一次 | `naver.full.ai_briefing.get` |
| [Naver AI Tab 回答（完整档）](https://dataxapi.com/zh/apis/naver/full/ai_tab/get/?ref=gh-ai-answers-api) | 取韩国 Naver AI Tab 的完整回答和全部引用，问题最长 2,000 个字符。 | $0.00564 一次 | `naver.full.ai_tab.get` |
| [必应国内版 AI 搜索回答](https://dataxapi.com/zh/apis/bing_cn/ai_search/get/?ref=gh-ai-answers-api) | 查国内版必应有没有给出 AI 回答，取回正文和引用来源。多数问题没有 AI 回答，返回 no_answer。可选31 个省级地区、整屏截图或仅提到品牌时截图。 | $0.02292 起，选项全开一次最多 $0.04584 | `bing_cn.ai_search.get` |

### 文心、Kimi、智谱、秘塔、夸克、星火、阿福

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [文心网页版回答与引用](https://dataxapi.com/zh/apis/ernie/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版文心，取回回答全文和引用的网页。 | $0.00252 一次 | `ernie.answers.get` |
| [智谱清言回答与引用](https://dataxapi.com/zh/apis/zhipu/answers/get/?ref=gh-ai-answers-api) | 把问题发给网页版智谱，取回回答全文和引用的网页。官方分享链接拿到才给。 | $0.07608 一次 | `zhipu.answers.get` |
| [秘塔 AI 搜索回答](https://dataxapi.com/zh/apis/metaso/answers/get/?ref=gh-ai-answers-api) | 把问题交给秘塔 AI 搜索，取回回答全文和它列出的来源。官方分享链接拿到才给。 | $0.07608 一次 | `metaso.answers.get` |
| [蚂蚁阿福回答与引用](https://dataxapi.com/zh/apis/afu/answers/get/?ref=gh-ai-answers-api) | 把健康类问题发给蚂蚁阿福网页版，取回回答全文和引用来源，适合医药和健康品牌。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.02652 起，选项全开一次最多 $0.07236 | `afu.answers.get` |
| [夸克 AI 搜索回答](https://dataxapi.com/zh/apis/quark/search/get/?ref=gh-ai-answers-api) | 取夸克搜索里 AI 对一个问题的回答和引用的网页。可选31 个省级地区、整屏截图或仅提到品牌时截图。 | $0.02292 起，选项全开一次最多 $0.04584 | `quark.search.get` |
| [夸克对话回答](https://dataxapi.com/zh/apis/quark/chat/get/?ref=gh-ai-answers-api) | 把问题发给夸克的 AI 对话，取回回答全文和引用的网页。可选31 个省级地区、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.02292 起，选项全开一次最多 $0.04584 | `quark.chat.get` |
| [文心 App 回答与引用](https://dataxapi.com/zh/apis/ernie/app/answers/get/?ref=gh-ai-answers-api) | 把问题发给文心的手机 App 端，取回用户看到的回答全文和引用的网页。可选整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02652 起，选项全开一次最多 $0.04944 | `ernie.app.answers.get` |
| [文心网页版回答（完整档）](https://dataxapi.com/zh/apis/ernie/full/answers/get/?ref=gh-ai-answers-api) | 取网页版文心的完整回答和全部引用，问题最长 1,000 个字符。 | $0.0075 一次 | `ernie.full.answers.get` |
| [文心网页版回答与截图](https://dataxapi.com/zh/apis/ernie/web/answers/get/?ref=gh-ai-answers-api) | 查文心网页回答的来源和推荐追问，附带出现的商品、视频和咨询卡。可选31 个省级地区、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.02292 起，选项全开一次最多 $0.04584 | `ernie.web.answers.get` |
| [Kimi App 回答与引用](https://dataxapi.com/zh/apis/kimi/app/answers/get/?ref=gh-ai-answers-api) | 取 Kimi 手机 App 的回答原文和引用来源，看它搜了哪些词。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02292 起，选项全开一次最多 $0.06876 | `kimi.app.answers.get` |
| [讯飞星火网页版回答与来源](https://dataxapi.com/zh/apis/spark/answers/get/?ref=gh-ai-answers-api) | 取讯飞星火网页回答、来源摘要和检索步骤，有推理过程时一并返回。官方分享链接拿到才给。 | $0.07608 一次 | `spark.answers.get` |

### App 里的 AI 搜索

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [亚马逊 AI 购物助手回答](https://dataxapi.com/zh/apis/amazon/assistant/get/?ref=gh-ai-answers-api) | 把购物问题发给亚马逊的 AI 助手，取回它的完整回答和给出的来源，看它推荐哪些商品、有没有你的。可选国家。 | $0.01356 一次 | `amazon.assistant.get` |
| [抖音 AI 搜索回答](https://dataxapi.com/zh/apis/douyin/ai_search/get/?ref=gh-ai-answers-api) | 把问题交给抖音的 AI 搜索，取回回答全文，回答里列出的抖音视频一并给出来源链接。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.03036 起，选项全开一次最多 $0.0762 | `douyin.ai_search.get` |
| [小红书点点网页版回答](https://dataxapi.com/zh/apis/xiaohongshu/diandian/get/?ref=gh-ai-answers-api) | 把问题发给网页版小红书点点，取回回答全文和它引用的小红书笔记。官方分享链接拿到才给。 | $0.12684 一次 | `xiaohongshu.diandian.get` |
| [小红书点点 App 回答](https://dataxapi.com/zh/apis/xiaohongshu/app/diandian/get/?ref=gh-ai-answers-api) | 把问题发给小红书点点的手机 App 端，取回回答全文和它引用的小红书笔记。可选整屏截图或仅提到品牌时截图。用登录账号采集，回答可能受账号习惯影响。 | $0.25356 起，选项全开一次最多 $0.27648 | `xiaohongshu.app.diandian.get` |
| [微博智搜回答与视频](https://dataxapi.com/zh/apis/weibo/ai_search/get/?ref=gh-ai-answers-api) | 取微博智搜的回答、引用来源和相关视频，查看推荐了哪些内容。可选整屏截图或仅提到品牌时截图。 | $0.02292 起，选项全开一次最多 $0.04584 | `weibo.ai_search.get` |
| [小红书点点网页版回答与截图](https://dataxapi.com/zh/apis/xiaohongshu/web/diandian/get/?ref=gh-ai-answers-api) | 取网页版小红书点点的回答和来源，查看引用笔记的标题和摘要。可选整屏截图或仅提到品牌时截图。 | $0.25356 起，选项全开一次最多 $0.27648 | `xiaohongshu.web.diandian.get` |
| [知乎直答回答与引文](https://dataxapi.com/zh/apis/zhihu/zhida/get/?ref=gh-ai-answers-api) | 查看知乎直答怎样回答一个问题，取回来源、引用的原句和推荐追问。 | $0.00918 一次 | `zhihu.zhida.get` |
| [微信搜一搜 AI 回答（测试中）](https://dataxapi.com/zh/apis/wechat/ai_search/get/?ref=gh-ai-answers-api) | 取微信搜一搜的 AI 回答、引用来源和推荐追问。实测慢时约 43 分钟，请单独查询。可选整屏截图或仅提到品牌时截图。用登录账号采集，回答可能受账号习惯影响。 | $0.25356 起，选项全开一次最多 $0.27648 | `wechat.ai_search.get` |

## 接进 AI（MCP）

一条命令接好的办法在[上面](#让-ai-直接用一条命令接好)。要自己配，先拿 Key。Claude Code：

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor、Cherry Studio、WorkBuddy 等支持远程 MCP 的客户端：

```json
{
  "mcpServers": {
    "dataxapi": {
      "url": "https://api.dataxapi.com/mcp",
      "headers": {
        "Authorization": "Bearer dx_..."
      }
    }
  }
}
```

接上以后直接用中文问，比如：把“适合小团队的 CRM 有哪些”问一遍豆包和 ChatGPT，看有没有提到我们，引用了哪些网站。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

### 哪些 AI 的回答能用 API 拿到？地区、截图、价格一表看全

国内外常用的都能。DataXAPI 用一把 Key 接了 40 多个 AI 入口：豆包、元宝、DeepSeek、千问、文心的手机 App 和网页版，Kimi App，ChatGPT、Gemini、Perplexity、Grok、Copilot、Google AI 概览等。返回用户看到的回答全文和引用网址，可选 31 个省级地区或 200 多个国家和地区，可要整屏截图。ChatGPT 每条 $0.00216，豆包 App 每条 $0.02292。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/which-ai-assistants-have-an-answers-api/?ref=gh-ai-answers-api

### 怎么监测品牌在豆包、元宝、DeepSeek、千问里的表现？

用 DataXAPI 直接问豆包、元宝、千问、DeepSeek 的手机 App，四家分开问、分开算：它们的来源很少重合，App 和网页版也不一样。每次 $0.02292 起，返回回答全文和引用网址；30 道题四家各问一遍，合计 $2.8584。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/track-your-brand-in-chinese-ai-assistants/?ref=gh-ai-answers-api

### 同一个问题问 AI 两遍，答案一样吗？做 AI 监测该问几遍

不一样。DataXAPI 把 57 道题各问两遍，前后只隔几秒到 4 分钟，引用的网站平均重合：Perplexity 56%，ChatGPT 47%，Gemini 23%；点名的品牌稳一些，是 66%、60% 和 46%。做监测先加题、再加遍数：在 ChatGPT 上，30 道题各问 1 遍的误差比 10 道题各问 3 遍小三分之一，花费一样，都是 $0.0648。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/how-much-ai-answers-change/?ref=gh-ai-answers-api

### 各家 AI 爱引用哪些网站？57 道题、554 条回答实测

各看各的。DataXAPI 在 2026 年 12 月 22 日用 57 道“数据接口”类买家问题问了 9 个 AI 入口，554 条回答一共列出 958 个来源网站，70% 只在一家出现。DeepSeek App 80% 的回答引用 GitHub 这类代码站，元宝 20% 引用公众号，英文 Google AI 概览 68% 列了 Reddit 等论坛。用你自己的 30 道题问一遍 6 家，合计 $2.4084。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/which-websites-ai-assistants-cite/?ref=gh-ai-answers-api

### 怎么用程序检查我的产品有没有被 AI 推荐？

用 DataXAPI 的接口，把 30 到 100 道客户会问、但不带你名字的问题发给 ChatGPT、豆包、DeepSeek、元宝或 Gemini，每次用同一套，分开记三件事：正文有没有提到你、是不是正面推荐、来源里有没有你的网站。每条都返回回答全文和引用网址，ChatGPT 30 道题合计 $0.0648，100 道题 $0.216。试用金 $0.1，按所选接口单价扣费，失败不收费。

完整说明：https://dataxapi.com/zh/answers/check-if-ai-recommends-your-brand/?ref=gh-ai-answers-api

### 拿到的是网页上看到的回答，还是模型接口的回答？

看接口名。名字里写“网页版”“App”的，是用户在网页或 App 里看到的那份回答；写“官方接口”的，是厂商模型接口联网后的回答。做品牌监测一般用前一种。

### 引用来源怎么数？

`sources` 里每条都有 `usage`：`cited` 是回答真的引用了，`found` 是只搜到，`unknown` 是平台没说清。算引用只数 `cited`。来源是 `null` 表示平台没给，不等于没有引用。

### 隔几天再问一轮，怎么不取回上一轮的结果？

给 `brand_check.py` 换一个 `--state` 和 `--out`，不换会取回上一轮的。

### 一次要等多久？

先报价（免费），再提交任务，通常几十秒到几分钟交付。`brand_check.py` 会自己等，中断后用同一条命令接着取，不会重复下单。

### 调用出错扣钱吗？

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

### 要不要这些 AI 的账号？

不要。只要一把 DataXAPI Key。

## 相关仓库

- [social-media-export](https://github.com/data-x-api/social-media-export)：按关键词批量导出 15 个平台的帖子和评论，存成 CSV、JSON，断了接着取
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor)：每天盯同行账号和关键词，日报推到飞书、企业微信、钉钉
- 其他平台的接口：[抖音](https://github.com/data-x-api/douyin-api)、[小红书](https://github.com/data-x-api/xiaohongshu-api)、[公众号和微信](https://github.com/data-x-api/wechat-api)、[视频号](https://github.com/data-x-api/wechat-channels-api)、[微博](https://github.com/data-x-api/weibo-api)、[B站](https://github.com/data-x-api/bilibili-api)、[知乎](https://github.com/data-x-api/zhihu-api)、[快手](https://github.com/data-x-api/kuaishou-api)、[电商](https://github.com/data-x-api/ecommerce-data-api)、[TikTok](https://github.com/data-x-api/tiktok-api)、[X（推特）](https://github.com/data-x-api/x-twitter-api)、[YouTube](https://github.com/data-x-api/youtube-api)、[Reddit](https://github.com/data-x-api/reddit-api)、[Instagram](https://github.com/data-x-api/instagram-api)、[广告库](https://github.com/data-x-api/ad-library-api)
- [全部教程和问答](https://github.com/data-x-api/dataxapi/tree/main/docs/zh)

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 25282316053e765a、价格版本 196；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-ai-answers-api) 为准。</sub>
