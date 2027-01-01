#!/usr/bin/env python3
"""Local weekly brand checks. See weekly.md. Python 3.9+, no extra packages."""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
import uuid
from collections import defaultdict
from datetime import date, timedelta
from decimal import Decimal
from functools import partial
from pathlib import Path

# Published examples ship dataxapi.py alongside this file. The source tree shares it.
shared = Path(__file__).resolve().parent.parent.parent / "_shared"
if not Path(__file__).with_name("dataxapi.py").exists() and (shared / "dataxapi.py").is_file():
    sys.path.insert(0, str(shared))

from brand_check import ENGINES, PER_JOB, QuoteExpired, ask
from dataxapi import cell, need_key, say

SOURCE = say("gh-ai-weekly", "gh-ai-weekly-en")
request = partial(ask, source=SOURCE)
# Keep "deepseek" (web) distinct from the official API with web search.
AI = {key: value[1] for key, value in ENGINES.items()}
AI["deepseek_api"] = "deepseek.answers.get"
MAX_REPEAT = 20


def read_plan(path, engines, repeat=1):
    with path.open(encoding="utf-8-sig", newline="") as file:
        rows = csv.DictReader(file)
        if not rows.fieldnames or "prompt" not in rows.fieldnames:
            raise SystemExit(say("CSV 需要 prompt 列", "The CSV needs a prompt column"))
        questions = []
        for row in rows:
            if None in row or not (row["prompt"] or "").strip():
                raise SystemExit(say("检查 CSV 行", "Check CSV line") + f" {rows.line_num}")
            questions.append(row["prompt"].strip())
    if not questions:
        raise SystemExit(say("题目表为空", "Empty CSV"))
    if not engines or len(set(engines)) != len(engines) or set(engines) - AI.keys():
        raise SystemExit(say("请选择不同的 AI", "Choose distinct engines") + " " + ", ".join(AI))
    return [dict(input={"capability": AI[e], "params": {"prompt": q}}, question=i, repeat=n)
            for i, q in enumerate(questions, 1) for e in engines for n in range(1, repeat + 1)]


def save(path, state):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)


def quote(rows, indices):
    batches = []
    # The API refuses duplicate items. Group identical inputs and keep the
    # expanded local row indices in exactly the order of the returned seqs.
    groups = defaultdict(list)

    def flush():
        items, group = [], []
        for indices_for_input in groups.values():
            item = rows[indices_for_input[0]]["input"].copy()
            if len(indices_for_input) > 1:
                item["repeat"] = len(indices_for_input)
            items.append(item)
            group.extend(indices_for_input)
        offer = request("jobs/quote", {"items": items})
        batches.append(dict(indices=group, path=offer["submit"]["path"].split("/v1/")[1],
                            ref=offer["quote_ref"], cap=offer["total_max_charge"], key=str(uuid.uuid4())))
        groups.clear()

    for index in indices:
        key = input_key(rows[index])
        if sum(map(len, groups.values())) == PER_JOB or len(groups.get(key, ())) == MAX_REPEAT:
            flush()
        groups[key].append(index)
    if groups:
        flush()
    return batches


def confirm_batches(path, state, indices, args):
    pending = quote(state["rows"], indices)
    cap = sum(Decimal(b["cap"]) for b in pending)
    print(args.brand, len(indices), say("项，报价上限", "items, quote up to"), "$" + str(cap), flush=True)
    if not args.yes:
        print(say("加 --yes 查看报价并确认", "Add --yes to confirm after quoting"))
        return False
    total = spent(state) + cap
    if total > args.max_spend:
        raise SystemExit(say("超过整轮预算，未提交", "Round budget exceeded. No order placed."))
    if input(say(f"本轮累计最多 ${total}，输入 yes 下单 ", f"Round total up to ${total}. Type yes to order ")).strip() != "yes":
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    (path.parent / ".gitignore").write_text("*\n", encoding="utf-8")
    # Persist approved caps and keys before any submission, including replacement quotes.
    state.update(ceiling=str(total), pending=pending)
    save(path, state)
    return True


def collect(path, state):
    try:
        for batch in state["pending"]:
            if "job" in batch or batch.get("expired"):
                continue
            try:
                job = request(batch["path"], {"quote_ref": batch["ref"]}, X_Max_Price=batch["cap"],
                              Idempotency_Key=batch["key"])
            except QuoteExpired:
                # Same-key replay checks for an accepted job before quote expiry.
                batch["expired"] = True
                save(path, state)
                continue
            batch["job"] = job["job_id"]
            save(path, state)
            print(say("已下单", "Submitted"), batch["job"], flush=True)
    finally:
        # A lost receipt must never prevent retrieval of earlier purchases.
        # On failure, leave every unresolved batch and its original key intact.
        collect_known(path, state)
    state["pending"] = [b for b in state["pending"] if b.get("expired")]
    save(path, state)


def collect_known(path, state):
    for batch in state["pending"]:
        if "job" not in batch or batch.get("done"):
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


def input_key(row):
    item = row["input"]
    return item["capability"], json.dumps(item["params"], sort_keys=True, ensure_ascii=False, separators=(",", ":"))


def identity(row):
    return (*input_key(row), row.get("question"), row.get("repeat"))


def matches(current, previous):
    # Legacy rows have no sample numbers. Compare only unambiguous one-to-one inputs.
    def index(rows, key):
        groups = defaultdict(list)
        for row in rows:
            groups[key(row)].append(row)
        return groups

    own, prior = index(current, identity), index(previous, identity)
    now, before = index(current, input_key), index(previous, input_key)
    for row in current:
        key = identity(row)
        if None not in key and len(own[key]) == len(prior[key]) == 1:
            yield prior[key][0]
        elif len(now[key[:2]]) == len(before[key[:2]]) == 1:
            other = before[key[:2]][0]
            # A known question/repeat number can never match a different one.
            yield other if all(a is None or b is None or a == b for a, b in zip(key, identity(other))) else None
        else:
            yield None


def measure(row, brands):
    item = row.get("item", {})
    text = (item.get("text") or "").strip()
    answered = item.get("status") == "answered"
    hit = int(any(b in text.casefold() for b in brands)) if answered and text else None
    links = {"cited": set(), "found": set(), "unknown": set()}
    complete = answered and isinstance(item.get("sources"), list)
    if not complete:
        return hit, links, False
    for source in item["sources"]:
        url = source.get("url")
        if not url:
            complete = False
            continue
        usage = source.get("usage")
        if "cited" in source:
            flag = source["cited"]
            usage = "cited" if flag is True else "found" if flag is False else "unknown"
        links[usage if usage in links else "unknown"].add(url)
    return hit, links, complete


def report(folder, state, previous):
    headers = say("本轮 上轮 接口 问题 状态 提到 上轮提到 提及变化 来源列表 引用 仅搜到 用途不明 新增明确引用 不再明确引用 美元 错误 品牌 题号 重复序号 对照 引用状态 回答",
                  "round previous endpoint prompt status named prior_named delta sources cited found unknown new_cited dropped_cited USD error brand question repeat comparison citation_status answer").split()
    lines, failed = [], []
    stats = defaultdict(lambda: dict(answered=0, named=0, comparable=0, prior=0, current=0,
                                     usd=Decimal(0), failed=0, citation_unknown=0))
    for row, prior in zip(state["rows"], matches(state["rows"], previous.get("rows", []))):
        endpoint, prompt = row["input"]["capability"], row["input"]["params"]["prompt"]
        item = row["item"]
        hit, links, complete = measure(row, state["brands"])
        old, before, known = measure(prior or {}, state["brands"])
        delta = hit - old if None not in (hit, old) else None
        # With unclassified links, only compare confirmed citations when both lists are unambiguous.
        uncertain = not complete or bool(links["unknown"])
        comparable = not uncertain and known and not before["unknown"]
        added = links["cited"] - before["cited"]
        removed = before["cited"] - links["cited"]
        evidence = "unknown" if uncertain else "cited" if links["cited"] else "none"
        line = [state["round"], previous.get("round"), endpoint, prompt, item["status"], hit, old, delta,
                "available" if complete else "unknown", *["\n".join(sorted(group)) for group in links.values()],
                "\n".join(sorted(added)) if comparable else "unknown", "\n".join(sorted(removed)) if comparable else "unknown",
                row["usd"], item.get("error"), ",".join(state["brands"]),
                row.get("question"), row.get("repeat"), "matched" if prior else "unmatched", evidence, item.get("text")]
        lines.append(line)
        counts = stats[endpoint]
        counts["usd"] += Decimal(row["usd"])
        counts["citation_unknown"] += int(uncertain)
        if hit is not None:
            counts["answered"] += 1
            counts["named"] += hit
        if delta is not None:
            counts["comparable"] += 1
            counts["prior"] += old
            counts["current"] += hit
        if item["status"] == "failed":
            counts["failed"] += 1
            failed.append(line)
    totals = [say("接口 有效回答 提到 可比题 上轮可比提到 本轮可比提到 净变化 美元 失败 引用未知",
                  "endpoint answered named comparable prior_named current_named delta USD failed citation_unknown").split()]
    for endpoint, counts in sorted(stats.items()):
        answered = counts["answered"]
        named = counts["named"] if answered else "unknown"
        paired = [counts["prior"], counts["current"], counts["current"] - counts["prior"]]
        totals.append([endpoint, answered, named, counts["comparable"],
                       *(paired if counts["comparable"] else [None] * 3),
                       counts["usd"], counts["failed"], counts["citation_unknown"]])
        if folder is not None:
            print(endpoint, say("提到/有效回答", "named/answered"), f"{named}/{answered}" if answered else "unknown")
    if folder is None:
        writer = csv.writer(sys.stdout)
        writer.writerows(map(cell, line) for line in [headers, *lines, *totals])
        return
    for name, data in [("answers", [headers, *lines]), ("failed", [headers, *failed]), ("summary", totals)]:
        with (folder / (name + ".csv")).open("w", encoding="utf-8-sig", newline="") as file:
            csv.writer(file).writerows(map(cell, line) for line in data)
    print(folder, say("失败项", "failed"), len(failed), say("本轮累计", "round total"), "$" + str(spent(state)))


def spent(state):
    return sum((Decimal(r.get("usd", "0")) for r in state["rows"]), Decimal(0))


def demo():
    # Two fictional rounds. No key, network, input file or saved order.
    def sample(n, text, sources):
        return dict(input={"capability": AI["chatgpt"], "params": {"prompt": "Which CRM?"}},
                    question=1, repeat=n, usd="0",
                    item=dict(status="answered" if text else "failed", text=text, sources=sources))

    before = dict(round="2026-12-14", brands=["acme"], rows=[
        sample(1, "Try another tool.", [dict(url="https://example.com/old", usage="cited")]),
        sample(2, "Acme", []), sample(3, "Acme", None)])
    after = dict(round="2026-12-21", brands=["acme"], rows=[
        sample(1, "Try Acme.", [dict(url="https://example.com/new", usage="cited")]),
        sample(2, "Other", [dict(url="https://example.org", cited=None)]), sample(3, None, None)])
    report(None, before, {})
    report(None, after, before)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", type=Path, default=Path("questions.csv"))
    parser.add_argument("--brand")
    parser.add_argument("--repeat", type=int, default=1)
    parser.add_argument("--engine", default="doubao,deepseek_api,chatgpt")
    parser.add_argument("--out", type=Path, default=Path("weekly"))
    today = date.today()
    parser.add_argument("--round", type=date.fromisoformat, default=today - timedelta(days=today.weekday()))
    parser.add_argument("--max-spend", type=Decimal)
    parser.add_argument("--retry-failed", action="store_true")
    parser.add_argument("--yes", action="store_true", help="Enable an interactive purchase after quoting")
    parser.add_argument("--english", action="store_true")
    args = parser.parse_args()
    if args.brand is None and args.max_spend is None and not args.yes and not args.retry_failed:
        return demo()
    if args.brand is None or args.max_spend is None or not 1 <= args.repeat <= MAX_REPEAT:
        parser.error("--brand / --max-spend / --repeat 1..20")
    brands = sorted(set(s.strip().casefold() for s in args.brand.split(",") if s.strip()))
    if not brands or not args.max_spend.is_finite() or args.max_spend <= 0:
        parser.error("--brand / --max-spend")
    plan = read_plan(args.file, [e.strip() for e in args.engine.split(",")], args.repeat)
    folder = args.out / args.round.isoformat()
    path = folder / "state.json"
    if path.exists():
        state = json.loads(path.read_text(encoding="utf-8"))
        if (state["brands"] != brands or len(state["rows"]) != len(plan) or
                any(r["input"] != p["input"] or any(r[k] != p[k] for k in ("question", "repeat") if k in r)
                    for r, p in zip(state["rows"], plan))):
            parser.error(say("本轮题目、顺序、重复次数、品牌或 AI 变了。另选 --out", "Round differs. Choose another --out."))
    else:
        if args.retry_failed:
            parser.error(say("本轮尚未运行", "No such round yet"))
        state = dict(round=folder.name, brands=brands, rows=plan, pending=[])
    indices = [i for i, row in enumerate(state["rows"])
               if "item" not in row or (args.retry_failed and row["item"]["status"] == "failed")]
    if state["pending"] or indices:
        need_key(f"https://dataxapi.com/zh/signin/?button={SOURCE}")
        if not state["pending"]:
            if not confirm_batches(path, state, indices, args):
                return
        elif any("job" not in b and not b.get("expired") for b in state["pending"]):
            if not args.yes or Decimal(state["ceiling"]) > args.max_spend:
                collect_known(path, state)
                if not args.yes:
                    print(say("加 --yes 继续原订单", "Add --yes to resume the existing order"))
                    return
                raise SystemExit(say("超过整轮预算，未提交", "Round budget exceeded. No order placed."))
        collect(path, state)
        if state["pending"]:
            # Only explicitly expired, unaccepted batches remain. Reprice once
            # per invocation, after all accepted charges are known.
            remaining = [i for batch in state["pending"] for i in batch["indices"]]
            if not confirm_batches(path, state, remaining, args):
                return
            collect(path, state)
            if state["pending"]:
                raise SystemExit(say("新报价也已过期，请用原命令继续", "Replacement quote expired. Resume with the same command."))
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
