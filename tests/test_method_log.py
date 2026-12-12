import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import method_log


class MethodLogTest(unittest.TestCase):
    def setUp(self):
        self.data = {"methods": []}

    def test_add_use_improve_counts(self):
        method_log.cmd_add(self.data, "Cek live", "Buka halaman asli dulu")
        for _ in range(5):
            method_log.cmd_use(self.data, "Cek live")
        method_log.cmd_improve(self.data, "Cek live", "Tambah cek tombol submit")
        method_log.cmd_improve(self.data, "cek LIVE", "Catat jam verifikasi")
        m = self.data["methods"][0]
        self.assertEqual(m["uses"], 5)
        self.assertEqual(m["improvements"], 2)
        self.assertIsNotNone(m["last_used"])

    def test_duplicate_rejected(self):
        method_log.cmd_add(self.data, "A", "ringkasan")
        with self.assertRaises(ValueError):
            method_log.cmd_add(self.data, "a", "lain")

    def test_secret_rejected(self):
        with self.assertRaises(ValueError):
            method_log.cmd_add(self.data, "B", "api_key=abc123")
        with self.assertRaises(ValueError):
            method_log.cmd_add(self.data, "C", "token sk-1234567890abcdefghij")
        method_log.cmd_add(self.data, "D", "ringkasan bersih")
        with self.assertRaises(ValueError):
            method_log.cmd_improve(self.data, "D", "password: hunter2")

    def test_unknown_method_rejected(self):
        with self.assertRaises(ValueError):
            method_log.cmd_use(self.data, "tidak ada")

    def test_upgrade_threshold(self):
        method_log.cmd_add(self.data, "E", "ringkasan")
        for _ in range(4):
            method_log.cmd_use(self.data, "E")
        method_log.cmd_improve(self.data, "E", "satu")
        method_log.cmd_improve(self.data, "E", "dua")
        self.assertEqual(method_log.upgrade_candidates(self.data), [])
        method_log.cmd_use(self.data, "E")
        candidates = method_log.upgrade_candidates(self.data)
        self.assertEqual([c["name"] for c in candidates], ["E"])
        self.data["methods"][0]["upgrade_proposed"] = True
        self.assertEqual(method_log.upgrade_candidates(self.data), [])

    def test_roundtrip_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = str(Path(tmp) / "log.json")
            self.assertEqual(method_log.main(["--file", path, "add", "F", "ringkasan"]), 0)
            self.assertEqual(method_log.main(["--file", path, "use", "F"]), 0)
            data = json.loads(Path(path).read_text(encoding="utf-8"))
            self.assertEqual(data["methods"][0]["uses"], 1)

    def test_no_network_or_exec_primitives(self):
        source = (Path(__file__).resolve().parent.parent / "method_log.py").read_text(encoding="utf-8")
        for banned in ("import urllib", "import requests", "import socket", "import subprocess", "eval(", "exec(", "os.system"):
            self.assertNotIn(banned, source)


if __name__ == "__main__":
    unittest.main()
