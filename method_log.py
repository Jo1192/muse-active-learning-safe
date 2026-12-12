#!/usr/bin/env python3
"""Log metode lokal untuk Muse Active Learning Safe.

Hanya membaca/menulis file JSON lokal yang ditunjuk --file.
Tanpa jaringan, tanpa subprocess, tanpa eval/exec.
Entri yang mengandung pola rahasia ditolak.
"""
import argparse
import datetime
import json
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    re.compile(r"(?i)\b(api[_-]?key|secret|token|password|passwd|seed phrase|private key|mnemonic)\b\s*[:=]"),
    re.compile(r"\b(sk-[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{16,}|xox[baprs]-[A-Za-z0-9-]{10,})\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]

UPGRADE_MIN_USES = 5
UPGRADE_MIN_IMPROVEMENTS = 2


def reject_secrets(*texts):
    for text in texts:
        for pattern in SECRET_PATTERNS:
            if pattern.search(text or ""):
                raise ValueError("Entri ditolak: mengandung pola rahasia. Simpan rahasia di vault, bukan di log metode.")


def load(path):
    p = Path(path)
    if not p.exists():
        return {"methods": []}
    data = json.loads(p.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not isinstance(data.get("methods"), list):
        raise ValueError("Format file log tidak dikenal.")
    return data


def save(path, data):
    Path(path).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def find(data, name):
    for method in data["methods"]:
        if method["name"].lower() == name.lower():
            return method
    return None


def today():
    return datetime.date.today().isoformat()


def cmd_add(data, name, summary):
    reject_secrets(name, summary)
    if find(data, name):
        raise ValueError(f"Metode sudah ada: {name}")
    data["methods"].append({
        "name": name,
        "summary": summary,
        "uses": 0,
        "improvements": 0,
        "improvement_notes": [],
        "last_used": None,
        "created": today(),
        "upgrade_proposed": False,
    })
    return f"Ditambah: {name}"


def cmd_use(data, name):
    method = find(data, name)
    if not method:
        raise ValueError(f"Metode tidak ditemukan: {name}")
    method["uses"] += 1
    method["last_used"] = today()
    return f"{method['name']}: pakai ke-{method['uses']}"


def cmd_improve(data, name, note):
    reject_secrets(note)
    method = find(data, name)
    if not method:
        raise ValueError(f"Metode tidak ditemukan: {name}")
    method["improvements"] += 1
    method["improvement_notes"].append({"date": today(), "note": note})
    return f"{method['name']}: perbaikan ke-{method['improvements']}"


def upgrade_candidates(data):
    return [
        m for m in data["methods"]
        if m["uses"] >= UPGRADE_MIN_USES
        and m["improvements"] >= UPGRADE_MIN_IMPROVEMENTS
        and not m.get("upgrade_proposed")
    ]


def main(argv=None):
    parser = argparse.ArgumentParser(description="Log metode lokal (tanpa jaringan).")
    parser.add_argument("--file", required=True, help="Path file JSON log metode")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("add"); p.add_argument("name"); p.add_argument("summary")
    p = sub.add_parser("use"); p.add_argument("name")
    p = sub.add_parser("improve"); p.add_argument("name"); p.add_argument("note")
    sub.add_parser("list")
    sub.add_parser("upgrade-candidates")
    args = parser.parse_args(argv)

    try:
        data = load(args.file)
        if args.command == "add":
            print(cmd_add(data, args.name, args.summary)); save(args.file, data)
        elif args.command == "use":
            print(cmd_use(data, args.name)); save(args.file, data)
        elif args.command == "improve":
            print(cmd_improve(data, args.name, args.note)); save(args.file, data)
        elif args.command == "list":
            for m in data["methods"]:
                print(f"- {m['name']} | pakai {m['uses']} | perbaikan {m['improvements']} | terakhir {m['last_used'] or '-'}")
            if not data["methods"]:
                print("(kosong)")
        elif args.command == "upgrade-candidates":
            candidates = upgrade_candidates(data)
            for m in candidates:
                print(f"Kandidat upgrade skill: {m['name']} (pakai {m['uses']}, perbaikan {m['improvements']}) — usulkan ke user, jangan buat tanpa persetujuan.")
            if not candidates:
                print("Tidak ada kandidat upgrade.")
    except (ValueError, json.JSONDecodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
