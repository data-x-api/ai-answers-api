"""Run offline from examples/ with python3 -m unittest test_weekly."""
import csv
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

import weekly
import brand_check


class Weekly(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / "input.csv"
        self.file.write_text('prompt\n"One, two?"\n', encoding="utf-8-sig")
        self.orders, self.offers = [], []
        self.disconnect = False

    def api(self, path, body=None, **headers):
        if path == "jobs/quote":
            self.offers.append(body["items"])
            return dict(quote_ref=str(len(self.offers)), total_max_charge="0.1", submit={"path": "/v1/chatgpt/answers/get"})
        if path == "chatgpt/answers/get":
            self.assertEqual(headers["X_Max_Price"], "0.1")
            self.orders.append(headers["Idempotency_Key"])
            if self.disconnect:
                raise SystemExit("lost response")
            return {"job_id": body["quote_ref"]}
        if path.startswith("jobs/"):
            num = int(path.split("/")[1])
            expanded = [r for r in self.offers[num - 1] for _ in range(r.get("repeat", 1))]
            return dict(status="partial", items=[
                dict(seq=i, capability=row["capability"], status="failed" if num == 1 and i == 2 else "delivered",
                     charged="0" if num == 1 and i == 2 else "0.01", request_id=f"{num}-{i}")
                for i, row in enumerate(expanded, 1)])
        self.assertTrue(path.startswith("calls/"))
        return {"item": dict(status="answered", text="=Acme", sources=[])}

    def invoke(self, *args, answer="yes"):
        command = ["weekly.py", "--brand", "acme", "--out", str(self.root), "--file", str(self.file),
                   "--round", "2026-12-21", "--max-spend", "0.20", "--engine", "chatgpt,doubao", "--yes", *args]
        with patch.object(sys, "argv", command), patch.object(weekly, "request", self.api), patch.object(
                weekly, "need_key"), patch("builtins.input", return_value=answer):
            weekly.main()

    def rows(self, name, week="2026-12-21"):
        with (self.root / week / (name + ".csv")).open(encoding="utf-8-sig", newline="") as f:
            return list(csv.reader(f))[1:]

    def test_price_precedes_order_and_failure_only_retry(self):
        self.invoke(answer="no")
        self.assertEqual(self.orders, [])
        self.offers.clear()
        with self.assertRaises(SystemExit):
            self.invoke("--max-spend", "0.09")
        self.assertEqual(self.orders, [])
        self.offers.clear()
        self.invoke()
        self.assertEqual(self.rows("failed")[0][5], "")
        self.assertEqual(self.rows("answers")[0][-1], "'=Acme")
        self.invoke()
        self.assertEqual(len(self.orders), 1)
        self.invoke("--retry-failed")
        self.assertEqual(self.offers[-1], [self.offers[0][1]])
        self.assertEqual(self.rows("failed"), [])
        self.invoke("--round", "2026-12-28", "--engine", "doubao,chatgpt,deepseek_api")
        self.assertEqual([r[7] for r in self.rows("answers", "2026-12-28")], ["0", "0", ""])

    def test_demo_never_reads_keys_calls_api_or_writes_files(self):
        with patch.object(sys, "argv", ["weekly.py", "--out", str(self.root)]), patch.object(
                weekly, "request", side_effect=AssertionError), patch.object(weekly, "need_key", side_effect=AssertionError), patch(
                "sys.stdout", new_callable=io.StringIO) as output:
            weekly.main()
        self.assertEqual(list(self.root.iterdir()), [self.file])
        for value in ["2026-12-14", "2026-12-21", "unknown", "https://example.com/new", "https://example.com/old"]:
            self.assertIn(value, output.getvalue())

    def test_numbered_repeats_survive_resume_and_never_leak_into_quotes(self):
        self.file.write_text("prompt\nQ\nQ\n", encoding="utf-8")
        self.disconnect = True
        with self.assertRaises(SystemExit):
            self.invoke("--repeat", "2")
        self.disconnect = False
        self.invoke("--repeat", "2")
        self.assertEqual(self.orders, [self.orders[0]] * 2)
        self.assertEqual(len(self.offers), 1)
        self.assertEqual(len(self.offers[0]), 2)
        self.assertEqual([r["repeat"] for r in self.offers[0]], [4, 4])
        for item in self.offers[0]:
            self.assertEqual(set(item), {"capability", "params", "repeat"})
            self.assertEqual(item["params"], {"prompt": "Q"})
        state = json.loads((self.root / "2026-12-21/state.json").read_text())
        self.assertEqual(len({weekly.identity(r) for r in state["rows"]}), 8)
        with patch("sys.stderr", new_callable=io.StringIO) as error, self.assertRaises(SystemExit):
            self.invoke("--repeat", "1")
        self.assertIn("--out", error.getvalue())

    def test_split_repeats_at_api_limit_and_recover_interleaved_rows(self):
        self.file.write_text("prompt\nQ\nZ\nQ\n", encoding="utf-8")
        plan = weekly.read_plan(self.file, ["chatgpt"], 11)
        with patch.object(weekly, "request", self.api):
            batches = weekly.quote(plan, list(range(len(plan))))
        self.assertEqual([[r["repeat"] for r in batch] for batch in self.offers], [[20, 11], [2]])
        self.assertEqual(batches[0]["indices"], [*range(11), *range(22, 31), *range(11, 22)])
        self.assertEqual(batches[1]["indices"], [31, 32])

    def test_matching_guards_against_overwrite_param_changes_and_ambiguous_legacy(self):
        def row(params, **numbers):
            return dict(input=dict(capability="chatgpt.answers.get", params=params), **numbers)
        first = row(dict(prompt="Q", country="GB"), question=1, repeat=1)
        second = dict(first, repeat=2)
        other = dict(first, question=2)
        reordered = row(dict(country="GB", prompt="Q"), question=1, repeat=1)
        moved = row(dict(country="US", prompt="Q"), question=1, repeat=1)
        self.assertEqual(weekly.identity(first), weekly.identity(reordered))
        self.assertEqual(list(weekly.matches([first, second, other, moved], [second, reordered, other])),
                         [reordered, second, other, None])
        legacy = dict(input=first["input"])
        for current, previous in [([first], [legacy, legacy]), ([legacy, legacy], [first]),
                                  ([first, second], [legacy]), ([first], [first, first])]:
            self.assertEqual(list(weekly.matches(current, previous)), [None] * len(current))
        self.assertEqual(list(weekly.matches([first], [legacy])), [legacy])
        self.assertEqual(list(weekly.matches([moved], [legacy])), [None])

    def test_unknown_citations_never_imply_lost_links_or_zero_mentions(self):
        url = "https://example.org"
        base = dict(input=dict(capability="chatgpt.answers.get", params={"prompt": "Q"}), usd="0")
        def state(item):
            return dict(round="2026-12-21", brands=["acme"], rows=[dict(base, item=item)])
        previous = state(dict(status="answered", text="Acme", sources=[dict(url=url, cited=True)]))
        folder = self.root / "2026-12-21"
        folder.mkdir()
        for sources in [None, [dict(url=url, cited=None)], [dict(url=url, usage="unknown")], [dict(url=None)]]:
            weekly.report(folder, state(dict(status="answered", text="Acme", sources=sources)), previous)
            answer = self.rows("answers")[0]
            self.assertEqual(answer[12:14], ["unknown", "unknown"])
            self.assertEqual(answer[-2], "unknown")
        weekly.report(folder, state(dict(status="failed")), previous)
        self.assertEqual(self.rows("summary")[0][1:3], ["0", "unknown"])
        self.assertEqual(self.rows("answers")[0][-2], "unknown")
        weekly.report(folder, state(dict(status="answered", text="Other", sources=[])), previous)
        self.assertEqual(self.rows("answers")[0][13], url)
        self.assertEqual(self.rows("answers")[0][-2], "none")

    def test_only_explicit_expiry_preserves_message_as_a_distinct_exit(self):
        expired = dict(code="invalid_params", param="quote_ref", reason="quote_expired", message="same", message_zh="same")
        for status, body in [(400, expired), (400, dict(expired, reason="quote_used")),
                             (400, dict(expired, reason="quote_not_found")), (400, dict(expired, param="other")),
                             (400, dict(expired, code="other")), (403, expired)]:
            error = HTTPError("https://example.invalid", status, "", {}, io.BytesIO(json.dumps(body).encode()))
            with error, patch.dict("os.environ", DATAXAPI_API_KEY="offline"), patch.object(
                    brand_check, "urlopen", side_effect=error) as called, self.assertRaises(SystemExit) as failure:
                brand_check.ask("chatgpt/answers/get", {"quote_ref": "sample"})
            self.assertIs(type(failure.exception), brand_check.QuoteExpired if status == 400 and body == expired else SystemExit)
            self.assertEqual(failure.exception.code, weekly.say(f"没成：same（HTTP {status}）", f"Failed: same (HTTP {status})"))
            called.assert_called_once()

    def test_later_batch_expiry_collects_known_jobs_and_only_requotes_unaccepted_rows(self):
        self.file.write_text("prompt\nQ\nQ\n", encoding="utf-8")
        args = ("--engine", "chatgpt", "--repeat", "11")
        path = self.root / "2026-12-21/state.json"
        original = self.api
        submissions, reads = [], []
        def api(url, body=None, **headers):
            if url == "chatgpt/answers/get":
                ref = body["quote_ref"]
                submissions.append((ref, headers["Idempotency_Key"]))
                if ref == "2":
                    if len(submissions) == 2:
                        raise SystemExit("lost response")
                    raise brand_check.QuoteExpired("expired")
                return dict(job_id=ref)
            if url.startswith("jobs/") and url != "jobs/quote":
                reads.append(url)
                n = 20 if url == "jobs/1" else 2
                return dict(status="completed", items=[
                    dict(seq=i, capability="chatgpt.answers.get", status="delivered", charged="0.005",
                         request_id=f"{url[5:]}-{i}") for i in range(1, n + 1)])
            reply = original(url, body, **headers)
            if url == "jobs/quote" and len(self.offers) > 2:
                reply["total_max_charge"] = "0.15"
            return reply
        self.api = api
        with self.assertRaisesRegex(SystemExit, "lost response"):
            self.invoke(*args)
        saved = json.loads(path.read_text())
        self.assertEqual(reads, ["jobs/1"])
        self.assertEqual(saved["pending"][1]["key"], submissions[1][1])
        self.assertEqual(sum("item" in row for row in saved["rows"]), 20)
        self.assertEqual(weekly.spent(saved), weekly.Decimal("0.10"))
        self.assertEqual(len(self.offers), 2)
        with self.assertRaises(SystemExit):
            self.invoke(*args)  # 0.10 spent + new cap 0.15 exceeds the original 0.20.
        self.assertEqual(submissions[1], submissions[2])
        self.assertEqual(len(self.offers), 3)
        self.invoke(*args, "--max-spend", "0.25", answer="no")
        self.assertEqual(len(submissions), 3)
        self.assertEqual(json.loads(path.read_text())["pending"][0]["indices"], [20, 21])
        self.invoke(*args, "--max-spend", "0.25")
        final = json.loads(path.read_text())
        self.assertEqual(final["pending"], [])
        self.assertEqual(len(submissions), 4)
        self.assertNotIn(submissions[-1][1], {key for _, key in submissions[:-1]})
        self.assertTrue(all(offer == self.offers[1] for offer in self.offers[2:]))
        self.assertEqual(reads, ["jobs/1", "jobs/" + submissions[-1][0]])
        self.assertEqual(final["rows"][:20], saved["rows"][:20])
        self.assertEqual(len(self.rows("answers")), 22)
        self.assertEqual(weekly.spent(final), weekly.Decimal("0.11"))

    def test_ambiguous_submit_never_requotes_even_when_the_message_says_expired(self):
        self.disconnect = True
        with self.assertRaises(SystemExit):
            self.invoke()
        original = self.api
        def ambiguous(url, body=None, **headers):
            if url == "chatgpt/answers/get":
                self.orders.append(headers["Idempotency_Key"])
                raise SystemExit("quote_expired")
            return original(url, body, **headers)
        self.api = ambiguous
        with self.assertRaisesRegex(SystemExit, "quote_expired"):
            self.invoke()
        self.disconnect = False
        self.api = original
        self.invoke()
        self.assertEqual(self.orders, [self.orders[0]] * 3)
        self.assertEqual(len(self.offers), 1)

    def test_citations_without_prose_and_incomplete_mixed_links(self):
        folder = self.root / "2026-12-21"
        folder.mkdir()
        def sample(n, text, *usages):
            return dict(input=dict(capability="chatgpt.answers.get", params={"prompt": "Q"}), usd="0.01",
                        question=1, repeat=n, item=dict(status="answered", text=text,
                        sources=[dict(url="https://example.org/" + u, usage=u) for u in usages]))
        previous = dict(round="2026-12-14", rows=[sample(n, "Acme") for n in range(1, 4)])
        state = dict(round=folder.name, brands=["acme"], rows=[sample(1, None, "found"), sample(2, None, "cited"),
                                                             sample(3, "Acme", "cited", "unknown")])
        weekly.report(folder, state, previous)
        found, cited, mixed = self.rows("answers")
        self.assertEqual(found[5], "")
        self.assertEqual(found[10], "https://example.org/found")
        self.assertEqual(cited[5], "")
        self.assertEqual(cited[9], "https://example.org/cited")
        self.assertEqual(mixed[-2], "unknown")
        self.assertEqual(mixed[9:14], ["https://example.org/cited", "", "https://example.org/unknown", "unknown", "unknown"])
        self.assertEqual(self.rows("summary")[0][1:], ["1", "1", "1", "1", "1", "0", "0.03", "0", "1"])

    def test_lost_submit_reuses_key(self):
        self.disconnect = True
        with self.assertRaises(SystemExit):
            self.invoke()
        self.disconnect = False
        self.invoke()
        self.assertEqual(self.orders, [self.orders[0]] * 2)
        self.assertEqual(len(self.offers), 1)

    def test_batch_sizes_and_total_budget(self):
        self.file.write_text("prompt\n" + "\n".join(map(str, range(30))), encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.invoke("--engine", "doubao,deepseek_api,chatgpt", "--max-spend", "0.19")
        self.assertEqual(list(map(len, self.offers)), [60, 30])
        self.assertEqual(self.orders, [])

    def test_missing_and_mixed_sources(self):
        for status in ("no_answer", "refused", "failed"):
            self.assertIsNone(weekly.measure({"item": dict(status=status, text="acme")}, ["acme"])[0])
        row = dict(item=dict(status="answered", text="ACME", sources=None))
        self.assertFalse(weekly.measure(row, ["acme"])[2])
        row["item"]["sources"] = [dict(url=u, usage=u) for u in ("cited", "found", "unknown")]
        hit, links, complete = weekly.measure(row, ["acme"])
        self.assertEqual((hit, links, complete), (1, {u: {u} for u in ("cited", "found", "unknown")}, True))


if __name__ == "__main__":
    unittest.main()
