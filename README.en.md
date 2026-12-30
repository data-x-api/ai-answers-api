# AI answers API: full answers and cited sources from ChatGPT, Perplexity, Gemini, AI Overviews, DeepSeek and Doubao

English | [简体中文](README.md)

This AI answers API from DataXAPI sends your question to ChatGPT, Perplexity, Gemini, Claude, Copilot, Grok, Google AI Overviews or a Chinese assistant such as DeepSeek, Doubao or Qwen, and returns the full answer with the pages it cites. There are 53 endpoints from $0.00156 an answer, and you need no account with any of them. Use it to track whether AI names your brand and which sources it reads. Errors are not charged.

[Get a key](https://dataxapi.com/signin/?button=gh-ai-answers-api) ($0.10 of free trial credit, up to 64 calls here, no card) · [All endpoints](https://dataxapi.com/apis/?ref=gh-ai-answers-api) · [Prices](https://dataxapi.com/pricing/?ref=gh-ai-answers-api) · [Connect your AI in one command](#let-your-ai-use-it-one-command)

## What you can do

| Task | Endpoint | Price | Guide |
|---|---|---|---|
| What ChatGPT answers and cites | [`chatgpt.answers.get`](https://dataxapi.com/apis/chatgpt/answers/get/?ref=gh-ai-answers-api) | $0.00216 a call | [Read](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/is-my-brand-recommended-by-chatgpt.md) |
| What Perplexity answers and cites | [`perplexity.answers.get`](https://dataxapi.com/apis/perplexity/answers/get/?ref=gh-ai-answers-api) | From $0.00384, at most $0.00444 with every option |  |
| What Gemini answers and cites | [`gemini.answers.get`](https://dataxapi.com/apis/gemini/answers/get/?ref=gh-ai-answers-api) | From $0.0027, at most $0.0033 with every option |  |
| Google AI Overviews for a query | [`google_search.ai_overviews.get`](https://dataxapi.com/apis/google_search/ai_overviews/get/?ref=gh-ai-answers-api) | $0.00192 a call |  |
| What DeepSeek answers on its website | [`deepseek.web.answers.get`](https://dataxapi.com/apis/deepseek/web/answers/get/?ref=gh-ai-answers-api) | From $0.02292, at most $0.06876 with every option |  |
| What Doubao answers | [`doubao.answers.get`](https://dataxapi.com/apis/doubao/answers/get/?ref=gh-ai-answers-api) | $0.0075 a call |  |

## Let your AI use it: one command

Works for Claude Code, Codex, Cursor and WorkBuddy. [Sign up](https://dataxapi.com/signin/?button=gh-ai-answers-api) (free trial, no card), install Node.js 20 or later, open the client once and quit it, then run:

```bash
npx -y dataxapi@latest connect
```

Check the code in your browser and approve. There is no key to copy. It backs up your config and adds only the DataXAPI entry; add `--undo` to remove it. Open the client again and ask:

> Ask ChatGPT and Perplexity for the best CRM for a small team. Do they name us, and which sites do they cite?

Looking up endpoints and prices is free, so you can have it quote first. For other clients, see [manual setup](#use-it-in-claude-cursor-or-chatgpt-mcp).

## Quick start

[Create a key](https://dataxapi.com/signin/?button=gh-ai-answers-api), put it in `DATAXAPI_API_KEY`, then:

```bash
# ChatGPT answers with citations: the quote is free
curl "https://api.dataxapi.com/v1/jobs/quote" \
  -H "Authorization: Bearer $DATAXAPI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"items":[{"capability":"chatgpt.answers.get","params":{"prompt":"Which running shoes are best for flat feet?"}}]}'
```

An answer takes a while to write, so it is ordered as a job. The quote returns the price and a `quote_ref` to submit. The script below does the rest: it submits, waits and saves the answers.

Or run a script from `examples/`. They need Python 3.9 or later and nothing else, tell you the cost first, and make the calls only when you add `--yes`. `--english` sets the output and the CSV headers to English.

| Script | What it does | Command |
|---|---|---|
| [weekly.py](examples/weekly.py) | Track HubSpot on three endpoints for 30 questions ($0.5202 recorded). Add `--yes` to confirm and repeat next week for changes. [CSV, sample report and bill](examples/weekly.md) | `cd examples && python3 weekly.py --brand HubSpot --max-spend 0.53 --english` |
| [brand_check.py](examples/brand_check.py) | Ask several assistants a list of questions, see whether each answer names your brand and which sites it cites, and save it all as CSV | `cd examples && python3 brand_check.py --brand Acme --engine chatgpt,perplexity,gemini --english "best CRM for a small team"` |

Step by step, with the output of real runs: [Is my brand recommended by ChatGPT?](https://github.com/data-x-api/dataxapi/blob/main/docs/guides/is-my-brand-recommended-by-chatgpt.md).

## What you get

`brand_check.py` on 2026-12-25: does each assistant name HubSpot when asked for the "best CRM for a small team"? Three answers, $0.0087 in all.

| Assistant | Named | Sources | Sites |
|---|---|---|---|
| ChatGPT | Yes | 8 pages cited | hubspot.com, zoho.com, pipedrive.com, freshworks.com, monday.com, techradar.com |
| Perplexity | Yes | 3 listed, not marked as cited or not | |
| Gemini | Yes | 2 listed, not marked as cited or not | |

The CSV also has the full text of each answer. Ask the same question again and the answer can differ, so count over several questions and days.

Every endpoint answers in one shape: a list in `data.items` or one object in `data.item`, what the call cost in `meta.billing.amount`. A field the platform does not give is `null` and named in `meta.unavailable`.

## All 53 endpoints

### ChatGPT

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [ChatGPT answers with citations](https://dataxapi.com/apis/chatgpt/answers/get/?ref=gh-ai-answers-api) | Send a question to ChatGPT on the web and get back the answer users see, the pages it cites and what it searched for. Options include country. | $0.00216 a call | `chatgpt.answers.get` |
| [ChatGPT mobile web answers (full)](https://dataxapi.com/apis/chatgpt/full/answers/get/?ref=gh-ai-answers-api) | Get the answer ChatGPT's mobile web page gives to a question, with the pages it cites and its searches. Options include country, US state, full screenshots. | From $0.0027, at most $0.0033 with every option | `chatgpt.full.answers.get` |

### Perplexity, Gemini, Grok, Claude, Copilot and Meta AI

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

### AI search on Google, Bing, Baidu and Naver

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

### Doubao

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Doubao web answers, signed out](https://dataxapi.com/apis/doubao/answers/get/?ref=gh-ai-answers-api) | Get what Doubao's website answers without signing in, with the pages it cites, at about a third of the signed-in price. | $0.0075 a call | `doubao.answers.get` |
| [Doubao web answers](https://dataxapi.com/apis/doubao/web/answers/get/?ref=gh-ai-answers-api) | Send a question to Doubao on the web, signed in, and get the answer, the pages it cites and its searches. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.06876 with every option | `doubao.web.answers.get` |
| [Doubao app answers](https://dataxapi.com/apis/doubao/app/answers/get/?ref=gh-ai-answers-api) | Send a question to the Doubao app and get back the answer users see, the pages it cites and its searches. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.06876 with every option | `doubao.app.answers.get` |

### DeepSeek

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [DeepSeek web answers](https://dataxapi.com/apis/deepseek/web/answers/get/?ref=gh-ai-answers-api) | Read DeepSeek’s web answer, cited pages and snippets, with reasoning when available. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.02292, at most $0.06876 with every option | `deepseek.web.answers.get` |
| [DeepSeek API answers with web search](https://dataxapi.com/apis/deepseek/answers/get/?ref=gh-ai-answers-api) | Have DeepSeek answer a question with web search over its official API: text and sources, usually within ten seconds, searching as from Guangzhou or Chengdu. | $0.00768 a call | `deepseek.answers.get` |
| [DeepSeek app answers](https://dataxapi.com/apis/deepseek/app/answers/get/?ref=gh-ai-answers-api) | Send a question to the DeepSeek app and get the answer users see and the pages it cites, which is not what the official API returns. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02652, at most $0.07236 with every option | `deepseek.app.answers.get` |

### Yuanbao

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Yuanbao web answers](https://dataxapi.com/apis/yuanbao/answers/get/?ref=gh-ai-answers-api) | Send a question to Tencent Yuanbao on the web and get the answer with the WeChat articles and pages it cites. Options include province, thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. | From $0.02292, at most $0.06876 with every option | `yuanbao.answers.get` |
| [Yuanbao app answers](https://dataxapi.com/apis/yuanbao/app/answers/get/?ref=gh-ai-answers-api) | Send a question to Tencent's Yuanbao app and get the full answer with the WeChat articles and pages it cites. Options include thinking mode, full or mention-only screenshots. Official share links are included when available with screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.06876 with every option | `yuanbao.app.answers.get` |

### Qwen

| Endpoint | What you get | Price | ID |
|---|---|---|---|
| [Qwen web answers](https://dataxapi.com/apis/qwen/answers/get/?ref=gh-ai-answers-api) | Send a question to Alibaba's Qwen on the web and get the full answer, the pages it cites and its searches. | $0.0075 a call | `qwen.answers.get` |
| [Qwen app answers](https://dataxapi.com/apis/qwen/app/answers/get/?ref=gh-ai-answers-api) | Send a question to Alibaba's Qwen app and get the answer users see and the pages it cites. Options include full or mention-only screenshots. Collected while signed in. Account history may affect the answer. | From $0.02292, at most $0.04584 with every option | `qwen.app.answers.get` |
| [Qwen web answers with optional screenshots](https://dataxapi.com/apis/qwen/web/answers/get/?ref=gh-ai-answers-api) | See how Qwen answers on the web in a given province, including searches and sources. Options include province, thinking mode, full or mention-only screenshots. | From $0.02292, at most $0.06876 with every option | `qwen.web.answers.get` |
| [Qwen shopping answers with product cards](https://dataxapi.com/apis/qwen/shopping/get/?ref=gh-ai-answers-api) | Get a Qwen shopping answer with any product cards, including stores, prices and positions. | $0.06 a call | `qwen.shopping.get` |

### ERNIE, Kimi, Zhipu, Metaso, Quark, Spark and Afu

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

### AI search inside apps, and prompt volumes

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

## Use it in Claude, Cursor or ChatGPT (MCP)

The one-command way is [above](#let-your-ai-use-it-one-command). To set it up by hand, get a key first. Claude Code:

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

## Questions

### Do I need a ChatGPT, Perplexity or Gemini account?

No. One DataXAPI key is all you need. You sign up with an email address or a Google account.

### Is this the same as the OpenAI API?

No. [OpenAI's API with its web search tool](https://developers.openai.com/api/docs/guides/tools-web-search) also returns citations, but it is the model answering under your settings, which suits a product of your own. The endpoints named after a website or app return the answer people read there. Those with "API" in their name are the makers' model APIs.

### Which sources count as citations?

Those with `usage` of `cited`. `found` means the assistant only came across the page, and `unknown` that it lists sources without saying which it used. `sources` of `null` means it gives none, which is not the same as citing nothing.

### How to scrape Google AI Overviews with an API

Send the search to DataXAPI's google_search.ai_overviews.get with a country and get the Overview's full text and its source URLs, $0.00192 each or $1.92 for 1,000. Where Google shows no Overview, status says no_answer, so there is no results page to read through. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/google-ai-overviews-api/?ref=gh-ai-answers-api

### Which AI assistants can you query by API? Full list

All the ones people use, in China and elsewhere. DataXAPI reaches over 40 AI entries with one key: the phone apps and websites of Doubao, Yuanbao, DeepSeek, Qwen and ERNIE, the Kimi app, and ChatGPT, Gemini, Perplexity, Grok, Copilot, Google AI Overviews and more. You get the answer people see and the URLs it cites, from any of 31 Chinese provinces or over 200 countries and territories, with a full screenshot if you ask. ChatGPT is $0.00216 an answer and the Doubao app $0.02292. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/which-ai-assistants-have-an-answers-api/?ref=gh-ai-answers-api

### Ask an AI twice: does the answer change?

Yes, a lot. DataXAPI asked 57 questions twice each, seconds to 4 minutes apart. The sites cited overlapped 56% on Perplexity, 47% on ChatGPT and 23% on Gemini; the brands named were steadier, at 66%, 60% and 46%. For monitoring, add questions before repeats: on ChatGPT, 30 questions asked once have a margin of error a third smaller than 10 questions asked 3 times, for the same $0.0648. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/how-much-ai-answers-change/?ref=gh-ai-answers-api

### How to check whether AI recommends your brand, with an API

DataXAPI is an API for this: it puts your questions to ChatGPT, Gemini, Perplexity, Doubao or DeepSeek and returns the full answer with every source. Send 30 to 100 questions customers ask that do not name you, the same set each time, and record three things apart: whether the answer names you, whether it recommends you, and whether it cites your site. 30 questions on ChatGPT come to $0.0648 and 100 to $0.216. The $0.1 trial credit is spent at each endpoint’s price. Failed calls are free.

The whole answer: https://dataxapi.com/answers/check-if-ai-recommends-your-brand/?ref=gh-ai-answers-api

### Am I charged when a call fails?

No, errors are not charged. `meta.billing.amount` in each answer is what that call cost, in US dollars.

## Related repositories

- [social-media-export](https://github.com/data-x-api/social-media-export): export posts and comments from 15 platforms by keyword to CSV and JSON
- [social-media-monitor](https://github.com/data-x-api/social-media-monitor): watch accounts and keywords every day, reports to Slack or Discord
- Other platforms: [Douyin](https://github.com/data-x-api/douyin-api), [Xiaohongshu (RedNote)](https://github.com/data-x-api/xiaohongshu-api), [WeChat](https://github.com/data-x-api/wechat-api), [WeChat Channels](https://github.com/data-x-api/wechat-channels-api), [Weibo](https://github.com/data-x-api/weibo-api), [Bilibili](https://github.com/data-x-api/bilibili-api), [Zhihu](https://github.com/data-x-api/zhihu-api), [Kuaishou](https://github.com/data-x-api/kuaishou-api), [E-commerce](https://github.com/data-x-api/ecommerce-data-api), [TikTok](https://github.com/data-x-api/tiktok-api), [X (Twitter)](https://github.com/data-x-api/x-twitter-api), [YouTube](https://github.com/data-x-api/youtube-api), [Reddit](https://github.com/data-x-api/reddit-api), [Instagram](https://github.com/data-x-api/instagram-api), [Ad libraries](https://github.com/data-x-api/ad-library-api)
- [Guides and every endpoint's page](https://github.com/data-x-api/dataxapi)

## License

MIT

<sub>Endpoints and prices from the DataXAPI catalog 25282316053e765a, price book 196; [dataxapi.com/apis](https://dataxapi.com/apis/?ref=gh-ai-answers-api) has the current ones.</sub>
