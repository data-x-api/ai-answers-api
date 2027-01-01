#!/usr/bin/env python3
"""一批问题问几家 AI，看回答里有没有提到你的品牌、引用了哪些网站，存成 CSV。

    python3 brand_check.py --brand DataXAPI '小红书数据 API 哪家好'                      # 只报价，不提交
    python3 brand_check.py --brand DataXAPI '小红书数据 API 哪家好' --yes                # 真跑
    python3 brand_check.py --brand 你的品牌,YourBrand --file questions.txt --engine doubao,deepseek,yuanbao --yes

questions.txt 每行一个问题。中断了就用同一条命令再跑一次，会接着取，不会重复下单。
想隔几天再问一轮，换一个 --state 和 --out。
出错不收费。只用 Python 标准库，3.9 以上。
English output: add --english, e.g. python3 brand_check.py --brand Acme --engine chatgpt,perplexity,gemini --english "best CRM for a small team"
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import time
import uuid
from decimal import Decimal
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request

from dataxapi import BASE, cell, need_key, say, urlopen

SOURCE = say("gh-ai-answers-api", "gh-ai-answers-api-en")
SIGN_UP = f"https://dataxapi.com/zh/signin/?button={SOURCE}"
# AI：名字、接口、一个回答多少钱（美元，2026-12-23；下单前会拿到实时报价）
ENGINES = {
    "doubao": (say("豆包（网页版，未登录）", "Doubao web, signed out"), "doubao.answers.get", "0.0075"),
    "doubao_app": (say("豆包 App", "Doubao app"), "doubao.app.answers.get", "0.02292"),
    "deepseek": (say("DeepSeek 网页版", "DeepSeek"), "deepseek.web.answers.get", "0.02292"),
    "yuanbao": (say("元宝网页版", "Yuanbao"), "yuanbao.answers.get", "0.02292"),
    "qwen": (say("千问网页版", "Qwen"), "qwen.answers.get", "0.0075"),
    "kimi": (say("Kimi App", "Kimi app"), "kimi.app.answers.get", "0.02292"),
    "chatgpt": (say("ChatGPT 网页版", "ChatGPT"), "chatgpt.answers.get", "0.00216"),
    "perplexity": (say("Perplexity 网页版", "Perplexity"), "perplexity.answers.get", "0.00384"),
    "gemini": (say("Gemini 网页版", "Gemini"), "gemini.answers.get", "0.0027"),
    "google": (say("Google AI 概览", "Google AI Overviews"), "google_search.ai_overviews.get", "0.00192"),
}
PER_JOB = 60  # 一单最多 60 个回答


class QuoteExpired(SystemExit):
    """The service explicitly refused an expired quote before accepting an order."""


def ask(path: str, body: dict | None = None, *, source: str = SOURCE, **headers: str) -> dict:
    request = Request(
        BASE + path,
        data=None if body is None else json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {os.environ['DATAXAPI_API_KEY']}", "X-Source": source, "User-Agent": source,
                 "Content-Type": "application/json", **{k.replace("_", "-"): v for k, v in headers.items()}},
    )
    for wait in (3, 10, None):
        try:
            with urlopen(request, timeout=60) as response:
                return json.load(response)["data"]
        except HTTPError as error:
            text = error.read().decode("utf-8", "replace")
            # 同一个幂等键重发是安全的：已经下过的单不会再下一次。
            if wait is None or error.code not in (429, 500, 502, 503, 504):
                failure = SystemExit
                try:
                    detail = json.loads(text)
                    text = detail.get(say("message_zh", "message")) or text
                    if (error.code == 400 and detail.get("code") == "invalid_params" and
                            detail.get("param") == "quote_ref" and detail.get("reason") == "quote_expired"):
                        failure = QuoteExpired
                except ValueError:
                    pass
                raise failure(say(f"没成：{text}（HTTP {error.code}）", f"Failed: {text} (HTTP {error.code})")) from error
            if error.code == 429:
                try:
                    wait = max(wait, min(60, int(json.loads(text).get("retry_after_seconds") or 60)))
                except (AttributeError, TypeError, ValueError):
                    wait = 60
        except OSError as error:
            if wait is None:
                raise SystemExit(say(f"连不上接口：{error}。稍后用同一条命令再跑，会接着取。", f"Cannot reach the API: {error}. Run the same command again later and it picks up where it stopped.")) from error
        time.sleep(wait)
    raise AssertionError


def main() -> None:
    parser = argparse.ArgumentParser(description=say("看几家 AI 的回答里有没有提到你的品牌", "Check whether AI assistants name your brand, and which pages they cite"))
    parser.add_argument("questions", nargs="*", help=say("问题，每个用引号括起来", "the questions, each in quotes"))
    parser.add_argument("--file", help=say("问题文件，每行一个", "a file of questions, one per line"))
    parser.add_argument("--brand", required=True, help=say("品牌名，几种写法用逗号隔开", "the brand; separate its spellings with commas"))
    parser.add_argument("--engine", default="doubao,chatgpt", help=say("逗号分隔：", "comma-separated: ") + ",".join(ENGINES))
    parser.add_argument("--state", default="job.json", help=say("下单记录，中断后靠它接着取", "the record of the submitted job, used to resume"))
    parser.add_argument("--out", default="answers.csv")
    parser.add_argument("--yes", action="store_true", help=say("确认提交（不加只报价）", "submit it (without it, only the price is shown)"))
    parser.add_argument("--english", action="store_true", help="English output and CSV headers")
    args = parser.parse_args()

    questions = list(args.questions)
    if args.file:
        questions += [q.strip() for q in Path(args.file).read_text(encoding="utf-8").splitlines() if q.strip()]
    engines = [e.strip() for e in args.engine.split(",") if e.strip()]
    brands = [b.strip().lower() for b in args.brand.split(",") if b.strip()]
    if not questions or not brands:
        parser.error(say("至少给一个问题和一个品牌名", "give at least one question and one brand"))
    if [e for e in engines if e not in ENGINES]:
        parser.error(say("可选的 AI：", "choose from: ") + ", ".join(ENGINES))
    plan = [(e, q) for q in questions for e in engines]
    if len(plan) > PER_JOB:
        parser.error(say(f"一次最多 {PER_JOB} 个回答，现在是 {len(plan)} 个，分几次跑（换一个 --state 和 --out）",
                         f"at most {PER_JOB} answers a run, and this is {len(plan)}: split it, with another --state and --out"))

    estimate = sum(Decimal(ENGINES[e][2]) for e, _ in plan)
    print(say(f"{len(questions)} 个问题 × {len(engines)} 家 AI = {len(plan)} 个回答，最多 ${estimate}，出错不收费。",
              f"{len(questions)} question(s) x {len(engines)} assistant(s) = {len(plan)} answers: at most ${estimate}. Errors are not charged."))
    if not args.yes:
        print(say("加 --yes 真跑。", "Add --yes to run it."))
        return
    need_key(SIGN_UP)

    state = Path(args.state)
    saved = json.loads(state.read_text(encoding="utf-8")) if state.exists() else None
    if saved and saved["plan"] != [list(p) for p in plan]:
        parser.error(say(f"{args.state} 是另一批问题的下单记录，换一个 --state 和 --out", f"{args.state} belongs to another set of questions; give another --state and --out"))
    if not saved:
        quote = ask("jobs/quote", {"items": [{"capability": ENGINES[e][1], "params": {"prompt": q}} for e, q in plan]})
        if Decimal(quote["total_max_charge"]) > estimate:
            raise SystemExit(say(f"实时报价 ${quote['total_max_charge']}，比上面写的 ${estimate} 高，没有提交。现价见 https://dataxapi.com/prices.json",
                                 f"The live quote is ${quote['total_max_charge']}, above the ${estimate} shown, so nothing was submitted. Current prices: https://dataxapi.com/prices.json"))
        saved = {"plan": plan, "submit": quote["submit"]["path"].split("/v1/", 1)[1], "ref": quote["quote_ref"],
                 "cap": quote["total_max_charge"], "key": str(uuid.uuid4())}
        state.write_text(json.dumps(saved, ensure_ascii=False), encoding="utf-8")
    if not saved.get("job_id"):
        job = ask(saved["submit"], {"quote_ref": saved["ref"]}, X_Max_Price=saved["cap"], Idempotency_Key=saved["key"])
        saved["job_id"] = job["job_id"]
        state.write_text(json.dumps(saved, ensure_ascii=False), encoding="utf-8")

    print(say(f"已提交，任务 {saved['job_id']}，等结果……", f"Submitted as job {saved['job_id']}, waiting for the answers..."))
    deadline = time.time() + 20 * 60
    while True:
        job = ask(f"jobs/{saved['job_id']}")
        if job["status"] not in ("queued", "running", "pending", "processing"):
            break
        if time.time() > deadline:
            raise SystemExit(say("20 分钟还没全部交付。稍后用同一条命令再跑，会接着取，不会重复下单。",
                                 "Not all delivered after 20 minutes. Run the same command later: it picks up this job and does not order again."))
        time.sleep(8)

    rows, hits, answered, spent = [], 0, 0, Decimal(0)
    for (engine, question), part in zip(plan, sorted(job["items"], key=lambda i: i["seq"])):
        name = ENGINES[engine][0]
        spent += Decimal(str(part.get("charged") or 0))
        if part["status"] != "delivered":
            rows.append([name, question, say("没取到", "not fetched"), "", "", "", ""])
            print(say(f"{name}：{question} 没取到", f"{name}: not fetched. {question}"), file=sys.stderr)
            continue
        item = ask(f"calls/{part['request_id']}/result")["item"]
        text = item.get("text") or ""
        got = item["status"] == "answered"
        answered += got
        named = got and any(b in text.lower() for b in brands)
        hits += named
        sources = item.get("sources")
        cited = [s for s in sources or [] if s.get("usage") == "cited" and s.get("url")]
        # 有的平台只给来源列表，不说哪些真的引用了：照实写，不当成 0 个引用。
        unclear = [s for s in sources or [] if s.get("usage") == "unknown" and s.get("url")] if not cited else []
        domains = list(dict.fromkeys((urlsplit(s["url"]).hostname or "").removeprefix("www.") for s in cited or unclear))
        if sources is None:
            pages = say("平台没给来源", "no sources given")
        elif unclear:
            pages = say(f"{len(unclear)} 个来源，没标明是否引用", f"{len(unclear)} source{'s' * (len(unclear) != 1)} listed, not marked as cited or not")
        else:
            pages = say(f"引用 {len(cited)} 个网页", f"{len(cited)} page{'s' * (len(cited) != 1)} cited")
        state_name = {"answered": say("有回答", "answered"), "no_answer": say("没有回答", "no answer"), "refused": say("拒答", "refused")}.get(item["status"], item["status"])
        mention = say("提到了" if named else "没提到", "named" if named else "not named")
        rows.append([name, question, state_name, mention if got else "", pages, say("、", ", ").join(domains), text])
        print(say(f"{name}：{mention}，{pages}。{question}", f"{name}: {mention}, {pages}. {question}") if got else say(f"{name}：{state_name}。{question}", f"{name}: {state_name}. {question}"))

    with Path(args.out).open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(say("AI 问题 状态 有没有提到品牌 引用情况 引用或来源网站 回答全文", "assistant question status brand sources sites answer").split())
        for row in rows:
            writer.writerow(map(cell, row))
    print(say(f"{answered} 个回答里 {hits} 个提到品牌。写到 {args.out}，实际花费 ${spent}。", f"{hits} of {answered} answers name the brand. Written to {args.out}. Charged ${spent}."))


if __name__ == "__main__":
    main()
