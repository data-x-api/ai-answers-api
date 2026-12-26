#!/usr/bin/env python3
"""Local weekly brand checks. See weekly.md. Python 3.9+, no extra packages."""
from __future__ import annotations

import argparse
import csv
import json
import time
import uuid
from datetime import date, timedelta
from decimal import Decimal
from functools import partial
from pathlib import Path

from brand_check import ENGINES, PER_JOB, ask
from dataxapi import cell, need_key, say

SOURCE = say("gh-ai-weekly", "gh-ai-weekly-en")
request = partial(ask, source=SOURCE)
# Keep "deepseek" (web) distinct from the official API with web search.
AI = {key: value[1] for key, value in ENGINES.items()}
AI["deepseek_api"] = "deepseek.answers.get"


def read_plan(path, engines):
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if not rows.fieldnames or "prompt" not in rows.fieldnames:
            raise SystemExit(say("CSV 需要 prompt 列", "The CSV needs a prompt column"))
        questions = []
        for row in rows:
            if None in row or not (row["prompt"] or "").strip():
                raise SystemExit(say("检查 CSV 行", "Check CSV line") + f" {rows.line_num}")
            questions.append(row["prompt"].strip())
    if not questions or len(set(questions)) != len(questions):
        raise SystemExit(say("题目表为空或有重复题", "Empty CSV or duplicate questions"))
    if not engines or len(set(engines)) != len(engines) or set(engines) - AI.keys():
        raise SystemExit(say("请选择不同的 AI", "Choose distinct engines") + " " + ", ".join(AI))
    return [{"capability": AI[e], "params": {"prompt": q}} for q in questions for e in engines]


def save(path, state):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)


def quote(rows, indices):
    batches = []
    for start in range(0, len(indices), PER_JOB):
        group = indices[start:start + PER_JOB]
        offer = request("jobs/quote", {"items": [rows[i]["input"] for i in group]})
        batches.append(dict(indices=group, path=offer["submit"]["path"].split("/v1/")[1],
                            ref=offer["quote_ref"], cap=offer["total_max_charge"], key=str(uuid.uuid4())))
    return batches


def collect(path, state):
    # Save each idempotency key BEFORE sending, and each delivered answer before reading the next.
    for batch in state["pending"]:
        if "job" not in batch:
            job = request(batch["path"], {"quote_ref": batch["ref"]}, X_Max_Price=batch["cap"],
                          Idempotency_Key=batch["key"])
            batch["job"] = job["job_id"]
            save(path, state)
            print(say("已下单", "Submitted"), batch["job"], flush=True)
    for batch in state["pending"]:
        if batch.get("done"):
            continue
        while True:
            job = request("jobs/" + batch["job"])
            if job["status"] not in ("queued", "running"):
                break
            time.sleep(max(5, job.get("retry_after_seconds") or 5))
        parts = sorted(job["items"], key=lambda p: p["seq"])
        if [p["seq"] for p in parts] != list(range(1, len(batch["indices"]) + 1)):
            raise SystemExit(say("订单行号不完整，请重试", "Incomplete job sequence. Resume later."))
        for index, part in zip(batch["indices"], parts):
            row = state["rows"][index]
            if row.get("request") == part["request_id"]:
                continue
            if part["capability"] != row["input"]["capability"]:
                raise SystemExit(say("返回的接口与所选不符", "Unexpected endpoint"))
            item = (request(f"calls/{part['request_id']}/result")["item"] if part["status"] == "delivered"
                    else {"status": "failed", "error": part.get("error")})
            row.update(item=item, request=part["request_id"], usd=str(Decimal(row.get("usd", "0")) + Decimal(part["charged"])))
            save(path, state)
        batch["done"] = True
        save(path, state)
    state["pending"] = []
    save(path, state)


def identity(row):
    return row["input"]["capability"], row["input"]["params"]["prompt"]


def measure(row, brands):
    item = row.get("item", {})
    text = (item.get("text") or "").strip()
    answered = item.get("status") == "answered" and bool(text)
    hit = int(any(b in text.casefold() for b in brands)) if answered else None
    links = {"cited": set(), "found": set(), "unknown": set()}
    complete = answered and item.get("sources") is not None
    for source in item.get("sources") or []:
        url = source.get("url")
        if not url:
            complete = False
            continue
        usage = source.get("usage")
        links[usage if usage in links else "unknown"].add(url)
    return hit, links, complete


def report(folder, state, previous):
    prior = {identity(r): r for r in previous.get("rows", [])}
    headers = say("本轮 上轮 接口 问题 状态 提到 上轮提到 提及变化 来源列表 引用 仅搜到 用途不明 新增明确引用 不再明确引用 美元 错误 品牌 回答",
                  "round previous endpoint prompt status named prior_named delta sources cited found unknown new_cited dropped_cited USD error brand answer").split()
    lines, failed = [], []
    for row in state["rows"]:
        endpoint, prompt = identity(row)
        item = row["item"]
        hit, links, complete = measure(row, state["brands"])
        old, before, known = measure(prior.get(identity(row), {}), state["brands"])
        delta = hit - old if None not in (hit, old) else None
        # With unclassified links, only compare confirmed citations when both lists are unambiguous.
        comparable = complete and known and not (links["unknown"] or before["unknown"])
        added = links["cited"] - before["cited"]
        removed = before["cited"] - links["cited"]
        line = [folder.name, previous.get("round"), endpoint, prompt, item["status"], hit, old, delta,
                "available" if complete else "incomplete", *["\n".join(sorted(group)) for group in links.values()],
                "\n".join(sorted(added)) if comparable else "N/A", "\n".join(sorted(removed)) if comparable else "N/A",
                row["usd"], item.get("error"), ",".join(state["brands"]), item.get("text")]
        lines.append(line)
        if item["status"] == "failed":
            failed.append(line)
    totals = [say("接口 有效回答 提到 可比题 上轮可比提到 本轮可比提到 净变化 美元",
                  "endpoint answered named comparable prior_named current_named delta USD").split()]
    for endpoint in sorted(set(line[2] for line in lines)):
        hits = [line[5] for line in lines if line[2] == endpoint and line[5] is not None]
        matched = [line for line in lines if line[2] == endpoint and line[7] is not None]
        totals.append([endpoint, len(hits), sum(hits), len(matched),
                       *[sum(line[i] for line in matched) if matched else None for i in (6, 5, 7)],
                       sum(Decimal(line[14]) for line in lines if line[2] == endpoint)])
        print(endpoint, say("提到/有效回答", "named/answered"), f"{sum(hits)}/{len(hits)}")
    for name, data in [("answers", [headers, *lines]), ("failed", [headers, *failed]), ("summary", totals)]:
        with (folder / (name + ".csv")).open("w", encoding="utf-8-sig", newline="") as file:
            csv.writer(file).writerows(map(cell, line) for line in data)
    print(folder, say("失败项", "failed"), len(failed), say("本轮累计", "round total"), "$" + str(spent(state)))


def spent(state):
    return sum((Decimal(r.get("usd", "0")) for r in state["rows"]), Decimal(0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=Path("questions.csv"))
    parser.add_argument("--brand", required=True)
    parser.add_argument("--engine", default="doubao,deepseek_api,chatgpt")
    parser.add_argument("--out", type=Path, default=Path("weekly"))
    today = date.today()
    parser.add_argument("--round", type=date.fromisoformat, default=today - timedelta(days=today.weekday()))
    parser.add_argument("--max-spend", type=Decimal, required=True)
    parser.add_argument("--retry-failed", action="store_true")
    parser.add_argument("--yes", action="store_true", help="Enable an interactive purchase after quoting")
    parser.add_argument("--english", action="store_true")
    args = parser.parse_args()
    brands = sorted(set(s.strip().casefold() for s in args.brand.split(",") if s.strip()))
    if not brands or not args.max_spend.is_finite() or args.max_spend <= 0:
        parser.error("--brand / --max-spend")
    plan = read_plan(args.file, [e.strip() for e in args.engine.split(",")])
    folder = args.out / args.round.isoformat()
    path = folder / "state.json"
    if path.exists():
        state = json.loads(path.read_text(encoding="utf-8"))
        if state["brands"] != brands or [r["input"] for r in state["rows"]] != plan:
            parser.error(say("本轮题目、顺序、品牌或 AI 变了。另选 --out", "Round differs. Choose another --out."))
    else:
        if args.retry_failed:
            parser.error(say("本轮尚未运行", "No such round yet"))
        state = dict(round=folder.name, brands=brands, rows=[dict(input=p) for p in plan], pending=[])
    indices = [i for i, row in enumerate(state["rows"])
               if "item" not in row or (args.retry_failed and row["item"]["status"] == "failed")]
    if state["pending"] or indices:
        need_key(f"https://dataxapi.com/zh/signin/?button={SOURCE}")
        pending = state["pending"] or quote(state["rows"], indices)
        cap = sum(Decimal(b["cap"]) for b in pending)
        print(args.brand, sum(len(b["indices"]) for b in pending),
              say("项，报价上限", "items, quote up to"), "$" + str(cap), flush=True)
        if not args.yes:
            print(say("加 --yes 查看报价并确认", "Add --yes to confirm after quoting"))
            return
        total = Decimal(state["ceiling"]) if state["pending"] else spent(state) + cap
        if total > args.max_spend:
            raise SystemExit(say("超过整轮预算，未提交", "Round budget exceeded. No order placed."))
        if not state["pending"]:
            if input(say(f"本轮累计最多 ${total}，输入 yes 下单 ", f"Round total up to ${total}. Type yes to order ")).strip() != "yes":
                return
            folder.mkdir(parents=True, exist_ok=True)
            (folder / ".gitignore").write_text("*\n", encoding="utf-8")
            state["ceiling"] = str(total)
            state["pending"] = pending
            save(path, state)
        collect(path, state)
    previous = {}
    for other in sorted(args.out.glob("????-??-??/state.json"), reverse=True):
        if other.parent.name < folder.name:
            candidate = json.loads(other.read_text(encoding="utf-8"))
            if not candidate["pending"] and candidate["brands"] == brands:
                previous = candidate
                break
    report(folder, state, previous)


if __name__ == "__main__":
    main()
