"""Run offline from examples/ with python3 -m unittest test_weekly."""
import csv
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import weekly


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
            return dict(status="partial", items=[
                dict(seq=i, capability=row["capability"], status="failed" if num == 1 and i == 2 else "delivered",
                     charged="0" if num == 1 and i == 2 else "0.01", request_id=f"{num}-{i}")
                for i, row in enumerate(self.offers[num - 1], 1)])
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
