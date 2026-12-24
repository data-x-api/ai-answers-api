# AI 回答采集接口（AI answers API）：豆包、DeepSeek、元宝、千问、ChatGPT、Perplexity、Google AI 概览的回答和引用来源

**豆包回答采集 · DeepSeek 网页版回答 API · 元宝回答接口 · 千问回答接口 · ChatGPT 回答和引用 API · Google AI Overviews API · GEO 监测 · 品牌有没有被 AI 推荐**

这个仓库是 [DataXAPI](https://dataxapi.com/zh/?ref=gh-ai-answers-api) 的 AI 回答接口说明和能直接跑的脚本：52 个接口，一把 Key，按次付费，$0.00156 起，**出错不收费**。不用登录平台账号，不用 Cookie，不开浏览器。

[免费拿 Key：试用最多 333 次，不用绑卡](https://dataxapi.com/zh/signin/?button=gh-ai-answers-api) · [全部接口文档](https://dataxapi.com/zh/apis/?ref=gh-ai-answers-api) · [接进 AI（MCP）](#接进-aimcp) · [English](#english)

最低充 $10，余额不过期；支持支付宝、微信支付和银行卡。

## 全部 52 个接口

### 豆包

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [豆包网页版回答（未登录）](https://dataxapi.com/zh/apis/doubao/answers/get/?ref=gh-ai-answers-api) | 取没登录时网页版豆包给出的回答和引用网页，价格是登录版的三分之一左右，适合大批量看趋势。 | $0.0075 一次 | `doubao.answers.get` |
| [豆包网页版回答与引用](https://dataxapi.com/zh/apis/doubao/web/answers/get/?ref=gh-ai-answers-api) | 把问题发给登录后的网页版豆包，取回回答全文、引用网页和搜索词。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02292 起，选项全开一次最多 $0.06876 | `doubao.web.answers.get` |
| [豆包 App 回答与引用](https://dataxapi.com/zh/apis/doubao/app/answers/get/?ref=gh-ai-answers-api) | 把问题发给豆包的手机 App 端，取回用户看到的回答全文、引用网页和搜索词。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02292 起，选项全开一次最多 $0.06876 | `doubao.app.answers.get` |

### DeepSeek

| 接口 | 拿到什么 | 价格 | 编号 |
|---|---|---|---|
| [DeepSeek 联网回答（官方接口）](https://dataxapi.com/zh/apis/deepseek/answers/get/?ref=gh-ai-answers-api) | 让 DeepSeek 联网回答一个问题，走官方接口，通常十秒内返回正文和来源，可按广州、成都检索。 | $0.00768 一次 | `deepseek.answers.get` |
| [DeepSeek App 回答与引用](https://dataxapi.com/zh/apis/deepseek/app/answers/get/?ref=gh-ai-answers-api) | 把问题发给 DeepSeek 的手机 App 端，取回用户看到的回答全文和引用网页，和官方接口返回的不是同一份。可选深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。用登录账号采集，回答可能受账号习惯影响。 | $0.02652 起，选项全开一次最多 $0.07236 | `deepseek.app.answers.get` |
| [DeepSeek 网页版回答与引用](https://dataxapi.com/zh/apis/deepseek/web/answers/get/?ref=gh-ai-answers-api) | 取回网页版 DeepSeek 的回答、引用网页和摘要，有推理过程时一并返回。可选31 个省级地区、深度思考、整屏截图或仅提到品牌时截图。开启截图后，官方分享链接拿到才给。 | $0.02292 起，选项全开一次最多 $0.06876 | `deepseek.web.answers.get` |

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

### App 里的 AI 搜索和提问量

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

## 真实返回长什么样

`brand_check.py` 在 2026-12-23 跑的一次：问“中小企业用什么CRM系统好？”，看有没有提到“纷享销客”，三个回答一共 $0.03258。

| AI | 有没有提到 | 引用情况 | 网站（前四个） |
|---|---|---|---|
| 豆包（网页版，未登录） | 提到了 | 24 个来源，没标明是否引用 | geekflare.com、blog.hubspot.com、resources.rework.com、saascrmreview.com |
| ChatGPT 网页版 | 没提到 | 引用 10 个网页 | hubspot.com、zoho.com、pipedrive.com、freshworks.com |
| DeepSeek 网页版 | 提到了 | 引用 10 个网页 | pcmag.com、uk.pcmag.com、app.xiaomi.com、wap.seeyon.com |

同一题再问一次结果可能不同。完整表格里还有每个回答的全文。

每个接口都是同一种结构：列表在 `data.items`，单个在 `data.item`，下一页用 `page.next_cursor`，这次扣了多少在 `meta.billing.amount`，平台不给的字段为 `null` 并在 `meta.unavailable` 里写明。

## 快速开始

1. [拿一把 Key](https://dataxapi.com/zh/signin/?button=gh-ai-answers-api)（`dx_` 开头），放进环境变量：`export DATAXAPI_API_KEY=dx_...`
2. 先报价，免费，回一个 `quote_ref`；提交、等结果由下面的脚本代办：

```bash
curl "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"doubao.answers.get","params":{"prompt":"中小企业用什么CRM系统好？"}}]}'
```

3. 或者跑 `examples/` 里的脚本。只用 Python 标准库（3.9 以上）；不加 `--yes` 只报价、不调用，加了才真跑，跑完告诉你实际花了多少：

| 脚本 | 做什么 | 先看要花多少 |
|---|---|---|
| [brand_check.py](examples/brand_check.py) | 一批问题问几家 AI，看回答里有没有提到你的品牌、引用了哪些网站，存成 CSV | `cd examples && python3 brand_check.py --brand DataXAPI --engine doubao,chatgpt '小红书数据 API 哪家好'` |

## 接进 AI（MCP）

Claude Code：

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

接上以后直接用中文问，比如“把“适合小团队的 CRM 有哪些”问一遍豆包和 ChatGPT，看有没有提到我们，引用了哪些网站”。AI 花钱前可以先免费查接口和价格。也可以装成技能：`npx skills add data-x-api/skills`。

## 常见问题

**拿到的是网页上看到的回答，还是模型接口的回答？**

看接口名。名字里写“网页版”“App”的，是用户在网页或 App 里看到的那份回答；写“官方接口”的，是厂商模型接口联网后的回答。做品牌监测一般用前一种。

**引用来源怎么数？**

`sources` 里每条都有 `usage`：`cited` 是回答真的引用了，`found` 是只搜到，`unknown` 是平台没说清。算引用只数 `cited`。来源是 `null` 表示平台没给，不等于没有引用。

**同一个问题问两次，答案一样吗？**

常常不一样。只问一道题说明不了什么，要看比例就多备几道题、隔几天再问一轮。再问一轮时给 `brand_check.py` 换一个 `--state` 和 `--out`，不换会取回上一轮的结果。

**一次要等多久？**

先报价（免费），再提交任务，通常几十秒到几分钟交付。`brand_check.py` 会自己等，中断后用同一条命令接着取，不会重复下单。

**调用出错扣钱吗？**

不扣。每次返回里的 `meta.billing.amount` 写明这次扣了多少（美元）。

**要不要这些 AI 的账号？**

不要。只要一把 DataXAPI Key。

## English

This AI answers API from DataXAPI sends your question to ChatGPT, Perplexity, Gemini, Claude, Copilot, Grok, Google AI Overviews or a Chinese assistant such as DeepSeek, Doubao or Qwen, and returns the full answer with the pages it cites. There are 52 endpoints from $0.00156 an answer, and you need no account with any of them. Use it to track whether AI names your brand and which sources it reads. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-ai-answers-api) (free trial of up to 333 calls, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-ai-answers-api) · [Prices](https://dataxapi.com/prices.json?ref=gh-ai-answers-api)

### All 52 endpoints

#### ChatGPT

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get/?ref=gh-ai-answers-api) | Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for. Options include country. | $0.00216 a call | `chatgpt.answers.get` |
| [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get/?ref=gh-ai-answers-api) | Get the answer ChatGPT's mobile web page gives to a question, with the pages it cites and its searches. Options include country, US state, full screenshots. | From $0.0027, at most $0.0033 with every option | `chatgpt.full.answers.get` |

#### Perplexity, Gemini, Grok, Claude, Copilot and Meta AI

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Gemini answers with citations](https://dataxapi.com/apis/gemini/answers/get/?ref=gh-ai-answers-api) | Send a question to Gemini on the web and get back the full answer and the pages it cites. Options include country, US state, full screenshots. | From $0.0027, at most $0.0033 with every option | `gemini.answers.get` |
| [Perplexity answers with citations](https://dataxapi.com/apis/perplexity/answers/get/?ref=gh-ai-answers-api) | Send a question to Perplexity on the web and get back the full answer and every source it lists. Options include country, full screenshots. Collected while signed in. Account history may affect the answer. | From $0.00384, at most $0.00444 with every option | `perplexity.answers.get` |
| [Copilot answers with citations](https://dataxapi.com/apis/copilot/answers/get/?ref=gh-ai-answers-api) | Send a question to Copilot on the web and get back the full answer and the pages it cites. Options include country. | $0.00498 a call | `copilot.answers.get` |
| [Claude answers with web search](https://dataxapi.com/apis/claude/answers/get/?ref=gh-ai-answers-api) | Have Claude answer a question with web search over its official API: text, cited pages and searches, usually within ten seconds. | $0.02268 a call | `claude.answers.get` |
| [Perplexity Sonar API answers](https://dataxapi.com/apis/perplexity/api/answers/get/?ref=gh-ai-answers-api) | Ask Perplexity's own Sonar API a question with web search: answer and sources in seconds, to compare with the web version. | $0.01104 a call | `perplexity.api.answers.get` |
| [Meta AI answers](https://dataxapi.com/apis/meta_ai/answers/get/?ref=gh-ai-answers-api) | Send a question to Meta AI on the web and get the full answer and its sources: what the assistant behind Facebook and Instagram says. | $0.0045 a call | `meta_ai.answers.get` |
| [Grok web answers](https://dataxapi.com/apis/grok/answers/get/?ref=gh-ai-answers-api) | Get Grok’s web response along with its searches, sources and suggested follow-up questions. Options include country, full screenshots. | From $0.00522, at most $0.00582 with every option | `grok.answers.get` |
| [Claude web answers](https://dataxapi.com/apis/claude/web/answers/get/?ref=gh-ai-answers-api) | See Claude’s full web response, with sources when it searches the web. Options include country. | $0.00936 a call | `claude.web.answers.get` |
| [Meta AI web answers (full)](https://dataxapi.com/apis/meta_ai/full/answers/get/?ref=gh-ai-answers-api) | Get Meta AI’s local answer, cited sources and any place cards with addresses and ratings. Options include country, US state, full screenshots. | From $0.0045, at most $0.0051 with every option | `meta_ai.full.answers.get` |

#### AI search on Google, Bing, Baidu and Naver

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Google AI Overviews](https://dataxapi.com/apis/google_search/ai_overviews/get/?ref=gh-ai-answers-api) | See the AI Overview Google shows for a search: its full text and the pages it cites. Options include country, US state, city. | $0.00192 a call | `google_search.ai_overviews.get` |
| [Baidu AI Search answers](https://dataxapi.com/apis/baidu/answers/get/?ref=gh-ai-answers-api) | Ask Baidu AI Search a question and get the full answer and the pages it cites: what Baidu users read first. | $0.0075 a call | `baidu.answers.get` |
| [Google AI Mode answers](https://dataxapi.com/apis/google_search/ai_mode/get/?ref=gh-ai-answers-api) | Ask Google's AI Mode a question and get the full answer and the pages it cites. Options include country, US state, city, full screenshots. | From $0.00372, at most $0.00432 with every option | `google_search.ai_mode.get` |
| [Bing Copilot Search answers](https://dataxapi.com/apis/bing/copilot_search/get/?ref=gh-ai-answers-api) | Get the answer Copilot gives inside Bing search and the pages it cites: the AI answer Bing users see first. | $0.00156 a call | `bing.copilot_search.get` |
| [Naver AI Briefing](https://dataxapi.com/apis/naver/ai_briefing/get/?ref=gh-ai-answers-api) | Get the AI Briefing at the top of Naver, Korea's search engine: its full text and the pages it cites. | $0.00252 a call | `naver.ai_briefing.get` |
| [Naver AI Tab answers](https://dataxapi.com/apis/naver/ai_tab/get/?ref=gh-ai-answers-api) | Ask Naver's AI Tab a question and get the full answer and the pages it cites. | $0.00252 a call | `naver.ai_tab.get` |
| [Google AI Overviews (full)](https://dataxapi.com/apis/google_search/full/ai_overviews/get/?ref=gh-ai-answers-api) | Get the expanded AI Overview from Google US with all of its citations, for questions up to 2,000 characters. | $0.00564 a call | `google_search.full.ai_overviews.get` |
| [Bing Copilot Search answers (full)](https://dataxapi.com/apis/bing/full/copilot_search/get/?ref=gh-ai-answers-api) | Get the complete Bing Copilot Search answer with all of its citations. Options include country, US state, full screenshots. | From $0.00564, at most $0.00624 with every option | `bing.full.copilot_search.get` |
| [Naver AI Briefing (full)](https://dataxapi.com/apis/naver/full/ai_briefing/get/?ref=gh-ai-answers-api) | Get the expanded Naver AI Briefing with all of its citations, for questions up to 2,000 characters. | $0.00564 a call | `naver.full.ai_briefing.get` |
| [Naver AI Tab answers (full)](https://dataxapi.com/apis/naver/full/ai_tab/get/?ref=gh-ai-answers-api) | Get the complete Naver AI Tab answer with all of its citations, for questions up to 2,000 characters. | $0.00564 a call | `naver.full.ai_tab.get` |
| [Bing China AI Search answers](https://dataxapi.com/apis/bing_cn/ai_search/get/?ref=gh-ai-answers-api) | Check whether Bing China shows an AI answer and get its text and sources. Most queries return no_answer. Options include province, full or mention-only screenshots. | From $0.02292, at most $0.04584 with every option | `bing_cn.ai_search.get` |

#### Doubao

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get/?ref=gh-ai-answers-api) | Get what Doubao's website answers without signing in, with the pages it cites, at about a third of the signed-in price. | $0.0075 a call | `doubao.answers.get` |
| [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get/?ref=gh-ai-answers-api) | Send a question to Doubao on the web, signed in, and get the answer, the pages it cites and its searches. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.06876 with every option | `doubao.web.answers.get` |
| [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get/?ref=gh-ai-answers-api) | Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.06876 with every option | `doubao.app.answers.get` |

#### DeepSeek

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get/?ref=gh-ai-answers-api) | Have DeepSeek answer a question with web search over its official API: text and sources, usually within ten seconds, searching as from Guangzhou or Chengdu. | $0.00768 a call | `deepseek.answers.get` |
| [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get/?ref=gh-ai-answers-api) | Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02652, at most $0.07236 with every option | `deepseek.app.answers.get` |
| [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get/?ref=gh-ai-answers-api) | Read DeepSeek’s web answer, cited pages and snippets, with reasoning when available. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.02292, at most $0.06876 with every option | `deepseek.web.answers.get` |

#### Yuanbao

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get/?ref=gh-ai-answers-api) | Send a question to Tencent Yuanbao on the web and get the answer with the WeChat articles and pages it cites. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.02292, at most $0.06876 with every option | `yuanbao.answers.get` |
| [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get/?ref=gh-ai-answers-api) | Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.06876 with every option | `yuanbao.app.answers.get` |

#### Qwen

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get/?ref=gh-ai-answers-api) | Send a question to Alibaba's Qwen on the web and get the full answer, the pages it cites and its searches. | $0.0075 a call | `qwen.answers.get` |
| [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get/?ref=gh-ai-answers-api) | Send a question to Alibaba's Qwen app and get the answer users see and the pages it cites. Options include full or mention-only screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.04584 with every option | `qwen.app.answers.get` |
| [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get/?ref=gh-ai-answers-api) | See how Qwen answers on the web in a given province, including searches and sources. Options include province, thinking mode, full or mention-only screenshots. | From $0.02292, at most $0.06876 with every option | `qwen.web.answers.get` |

#### ERNIE, Kimi, Zhipu, Metaso, Quark, Spark and Afu

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [ERNIE web answers](https://dataxapi.com/apis/ernie/answers/get/?ref=gh-ai-answers-api) | Send a question to Baidu's ERNIE on the web and get the full answer and the pages it cites. | $0.00252 a call | `ernie.answers.get` |
| [Zhipu AI answers](https://dataxapi.com/apis/zhipu/answers/get/?ref=gh-ai-answers-api) | Send a question to Zhipu's assistant on the web and get the full answer and the pages it cites. Official share links are included when available. | $0.07608 a call | `zhipu.answers.get` |
| [Metaso AI search answers](https://dataxapi.com/apis/metaso/answers/get/?ref=gh-ai-answers-api) | Ask Metaso, a Chinese AI search engine, a question and get the full answer and the sources it lists. Official share links are included when available. | $0.07608 a call | `metaso.answers.get` |
| [Ant Afu answers](https://dataxapi.com/apis/afu/answers/get/?ref=gh-ai-answers-api) | Send a health question to Ant Group's Afu on the web and get the full answer and its sources. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.02652, at most $0.07236 with every option | `afu.answers.get` |
| [Quark AI search answers](https://dataxapi.com/apis/quark/search/get/?ref=gh-ai-answers-api) | Get the AI answer inside Quark search, Alibaba's search app, and the pages it cites. Options include province, full or mention-only screenshots. | From $0.02292, at most $0.04584 with every option | `quark.search.get` |
| [Quark chat answers](https://dataxapi.com/apis/quark/chat/get/?ref=gh-ai-answers-api) | Send a question to Quark's AI chat and get the full answer and the pages it cites. Options include province, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.02292, at most $0.04584 with every option | `quark.chat.get` |
| [ERNIE app answers](https://dataxapi.com/apis/ernie/app/answers/get/?ref=gh-ai-answers-api) | Send a question to Baidu's ERNIE app and get the answer users see and the pages it cites. Options include full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02652, at most $0.04944 with every option | `ernie.app.answers.get` |
| [ERNIE web answers (full)](https://dataxapi.com/apis/ernie/full/answers/get/?ref=gh-ai-answers-api) | Get the complete ERNIE web answer with all of its citations, for questions up to 1,000 characters. | $0.0075 a call | `ernie.full.answers.get` |
| [ERNIE web answers with optional screenshots](https://dataxapi.com/apis/ernie/web/answers/get/?ref=gh-ai-answers-api) | Get ERNIE’s web response with sources, follow-ups and any product, video or consultation cards shown. Options include province, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.02292, at most $0.04584 with every option | `ernie.web.answers.get` |
| [Kimi app answers](https://dataxapi.com/apis/kimi/app/answers/get/?ref=gh-ai-answers-api) | See the response in the Kimi mobile app, including the sources it cites and the searches it ran. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.06876 with every option | `kimi.app.answers.get` |
| [iFLYTEK Spark web answers](https://dataxapi.com/apis/spark/answers/get/?ref=gh-ai-answers-api) | Get Spark’s web answer, source snippets, search steps and any reasoning it provides. Official share links are included when available. | $0.07608 a call | `spark.answers.get` |

#### AI search inside apps, and prompt volumes

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Amazon AI shopping assistant answers](https://dataxapi.com/apis/amazon/assistant/get/?ref=gh-ai-answers-api) | Ask the AI shopping assistant on Amazon a question and get its full answer with any sources it gives: see what it recommends, and whether you are in it. Options include country. | $0.01356 a call | `amazon.assistant.get` |
| [Douyin AI Search answers](https://dataxapi.com/apis/douyin/ai_search/get/?ref=gh-ai-answers-api) | Ask Douyin's AI Search a question and get the full answer, with a link to each Douyin video it lists as a source. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.03036, at most $0.0762 with every option | `douyin.ai_search.get` |
| [Xiaohongshu Diandian answers](https://dataxapi.com/apis/xiaohongshu/diandian/get/?ref=gh-ai-answers-api) | Send a question to Diandian, Xiaohongshu's AI assistant, on the web and get the answer and the notes it cites. Official share links are included when available. | $0.12684 a call | `xiaohongshu.diandian.get` |
| [Xiaohongshu Diandian app answers](https://dataxapi.com/apis/xiaohongshu/app/diandian/get/?ref=gh-ai-answers-api) | Send a question to Diandian, Xiaohongshu's AI assistant, in its app and get the answer and the notes it cites. Options include full or mention-only screenshots. Collected while signed in. Account history may affect the answer. | From $0.25356, at most $0.27648 with every option | `xiaohongshu.app.diandian.get` |
| [Weibo AI Search answers and videos](https://dataxapi.com/apis/weibo/ai_search/get/?ref=gh-ai-answers-api) | See which videos Weibo AI Search recommends alongside the answer and its sources. Options include full or mention-only screenshots. | From $0.02292, at most $0.04584 with every option | `weibo.ai_search.get` |
| [Xiaohongshu Diandian web answers with screenshots](https://dataxapi.com/apis/xiaohongshu/web/diandian/get/?ref=gh-ai-answers-api) | Get Diandian’s web answer on Xiaohongshu with the titles and snippets of its sources. Options include full or mention-only screenshots. | From $0.25356, at most $0.27648 with every option | `xiaohongshu.web.diandian.get` |
| [Zhihu Zhida answers and quotes](https://dataxapi.com/apis/zhihu/zhida/get/?ref=gh-ai-answers-api) | Read a Zhihu Zhida answer with its sources, quoted passages and suggested follow-ups. | $0.00918 a call | `zhihu.zhida.get` |
| [WeChat AI Search answers (beta)](https://dataxapi.com/apis/wechat/ai_search/get/?ref=gh-ai-answers-api) | Get WeChat AI Search answers with sources and follow-ups. Allow about 43 minutes for slow responses and submit one at a time. Options include full or mention-only screenshots. Collected while signed in. Account history may affect the answer. | From $0.25356, at most $0.27648 with every option | `wechat.ai_search.get` |

### Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-ai-answers-api), then:

```bash
export DATAXAPI_API_KEY=dx_...
curl "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"chatgpt.answers.get","params":{"prompt":"Which running shoes are best for flat feet?"}}]}'
```

An answer takes a while to write, so it is ordered as a job. This call is the quote: it is free and returns the price and a `quote_ref` to submit. The script below does the rest: it submits, waits and saves the answers.

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, the next page in `page.next_cursor`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

Or run a script from `examples/`. They need Python 3.9 or later and nothing else, tell you the cost first, and make the calls only when you add `--yes`. `--english` sets the output and the CSV headers to English.

| Script | What it does | Command |
|---|---|---|
| [brand_check.py](examples/brand_check.py) | Ask several assistants a list of questions, see whether each answer names your brand and which sites it cites, and save it all as CSV | `cd examples && python3 brand_check.py --brand Acme --engine chatgpt,perplexity,gemini --english "best CRM for a small team"` |

Step by step, with the output of real runs: [Is my brand recommended by ChatGPT?](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/is-my-brand-recommended-by-chatgpt.md).

### Use it in Claude, Cursor or ChatGPT (MCP)

Claude Code:

```bash
claude mcp add --transport http --scope user dataxapi https://api.dataxapi.com/mcp --header "Authorization: Bearer $DATAXAPI_API_KEY"
```

Cursor, in `~/.cursor/mcp.json`:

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

ChatGPT and Claude on the web or desktop: add a custom connector with the address `https://api.dataxapi.com/mcp` and sign in to DataXAPI when asked. No key to paste.

Then ask in plain words, for example: "Ask ChatGPT and Perplexity for the best CRM for a small team. Do they name us, and which sites do they cite?" Your AI can look up endpoints and prices free before it spends anything.

### Questions

**Do I need a ChatGPT, Perplexity or Gemini account?**

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

**Am I charged when a call fails?**

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

**How do I get the next page?**

Where an answer has a `page.next_cursor`, send it back as `cursor` with the same parameters. Each page is a call of its own.

**Is this the same as the OpenAI API?**

No. [OpenAI's API with its web search tool](https://developers.openai.com/api/docs/guides/tools-web-search) also returns citations, but it is the model answering under your settings, which suits a product of your own. The endpoints named after a website or app return the answer people read there. Those with "API" in their name are the makers' model APIs.

**Which sources count as citations?**

Those with `usage` of `cited`. `found` means the assistant only came across the page, and `unknown` that it lists sources without saying which it used. `sources` of `null` means it gives none, which is not the same as citing nothing.

## License

MIT

<sub>接口和价格取自 DataXAPI 的目录 3e91a9267e4d952f、价格版本 133；以 [dataxapi.com/zh/apis](https://dataxapi.com/zh/apis/?ref=gh-ai-answers-api) 为准。</sub>
