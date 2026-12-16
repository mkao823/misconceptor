#!/usr/bin/env python3
"""Show what each condition says about one student answer.

By default this reads the stored predictions of the reported runs (no model
needed) and prints them side by side. With --live it calls the model again
for the chosen conditions, bypassing the response cache, so the output on
screen is produced while you watch (Ollama must be running).

    python scripts/demo.py                      # list the answer ids
    python scripts/demo.py E05.Q03.A18          # stored predictions, conditions 1 and 3
    python scripts/demo.py E05.Q03.A18 --conds 0 1 2 3 4 4b
    python scripts/demo.py E05.Q03.A18 --live   # call the model for conditions 1 and 3
"""
from __future__ import annotations

import argparse
import csv
import json
import subprocess
import sys
import tempfile
import textwrap
import time
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT))

from src.config import RESULTS_DIR  # noqa: E402
from src.schema import load_taxonomy  # noqa: E402

GOLD = REPO_ROOT / "annotation" / "gold_provisional.csv"

# The runs reported in the paper (README, "Reproducing the paper's results").
REPORTED_RUNS = {
    "0": "0_keyword_20261122-042257",
    "1": "1_gpt-oss-20b_20261122-042535",
    "2": "2_gpt-oss-20b_20261122-044046",
    "3": "3_gpt-oss-20b_20261122-045620",
    "4": "4_gpt-oss-20b_20261201-182939",
    "4b": "4b_gpt-oss-20b_20261201-190556",
}
NAMES = {
    "0": "Keyword baseline",
    "1": "Direct LLM (no course material, no taxonomy)",
    "2": "LLM + retrieved course material",
    "3": "LLM + course material + taxonomy and examples",
    "4": "Condition 3 + Critic loop",
    "4b": "Condition 3 with self-consistency (3 samples)",
}
LIVE_CONDS = ("0", "1", "2", "3")  # 4 and 4b need extra arguments; show them from the stored runs

BOLD, DIM, GREEN, RED, CYAN, RESET = "\033[1m", "\033[2m", "\033[32m", "\033[31m", "\033[36m", "\033[0m"


def wrap(text: str, indent: str = "    ", width: int = 88, first: str | None = None) -> str:
    """Wrap text; `first` replaces the indent on the first line (continuation lines hang)."""
    return textwrap.fill(" ".join(str(text).split()), width=width,
                         initial_indent=indent if first is None else first,
                         subsequent_indent=indent)


def read_rows() -> dict:
    with open(GOLD, newline="", encoding="utf-8") as f:
        return {r["id"]: r for r in csv.DictReader(f)}


def stored_prediction(run_id: str, answer_id: str) -> dict | None:
    path = RESULTS_DIR / run_id / "predictions.jsonl"
    with open(path, encoding="utf-8") as f:
        for line in f:
            rec = json.loads(line)
            if rec["id"] == answer_id:
                return rec
    return None


def live_prediction(cond: str, row: dict, model: str | None) -> tuple[dict | None, float]:
    """Run scripts/run_condition.py on a one-row sheet, without the cache."""
    with tempfile.TemporaryDirectory() as tmp:
        sheet = Path(tmp) / "one_row.csv"
        fields = ["id", "question_id", "question", "instructor_answer", "student_answer"]
        with open(sheet, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerow({k: row[k] for k in fields})
        cmd = [sys.executable, str(REPO_ROOT / "scripts" / "run_condition.py"), "--cond", cond,
               "--sheet", str(sheet), "--out-root", tmp, "--run-id", "demo", "--no-cache"]
        if model:
            cmd += ["--model", model]
        t0 = time.time()
        done = subprocess.run(cmd, capture_output=True, text=True, cwd=REPO_ROOT)
        seconds = time.time() - t0
        if done.returncode != 0:
            raise SystemExit(f"condition {cond} failed:\n{done.stdout}\n{done.stderr}")
        path = Path(tmp) / "demo" / "predictions.jsonl"
        lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
        return (json.loads(lines[0]) if lines else None), seconds


def show_prediction(cond: str, rec: dict | None, gold: str, descriptions: dict, note: str) -> None:
    print(f"{BOLD}Condition {cond}: {NAMES[cond]}{RESET} {DIM}{note}{RESET}")
    if rec is None:
        print(f"    {RED}no valid output for this answer{RESET}\n")
        return
    label = rec["label"]
    mark = f"{GREEN}matches the human label{RESET}" if label == gold else f"{RED}differs from the human label{RESET}"
    print(f"    label: {BOLD}{label}{RESET}   ({mark})")
    if label in descriptions:
        print(wrap(descriptions[label], indent="           ", first="    means: "))
    for ev in rec.get("evidence") or []:
        print(f"    {CYAN}quote from {ev['source']}:{RESET}")
        print(wrap(f'"{ev["span"]}"', indent="        "))
    print()


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("answer_id", nargs="?", help="an id from the evaluation sheet, e.g. E05.Q03.A18")
    ap.add_argument("--conds", nargs="+", default=["1", "3"], choices=list(REPORTED_RUNS),
                    help="conditions to show (default: 1 3)")
    ap.add_argument("--live", action="store_true",
                    help="call the model now instead of reading the stored runs (conditions 0 to 3)")
    ap.add_argument("--model", default=None, help="with --live: model to call (default: configs/models.yaml)")
    args = ap.parse_args()

    rows = read_rows()
    if not args.answer_id:
        for rid, r in rows.items():
            print(f"{rid:14} {r['primary_label']:26} {' '.join(r['student_answer'].split())[:70]}")
        return
    if args.answer_id not in rows:
        raise SystemExit(f"unknown answer id {args.answer_id}; run without arguments to list the ids")

    row = rows[args.answer_id]
    gold = row["primary_label"]
    descriptions = {it["id"]: it.get("description", "") for it in load_taxonomy()["items"]}

    print(f"\n{BOLD}Question{RESET}")
    print(wrap(row["question"]))
    print(f"{BOLD}Student answer{RESET} {DIM}({args.answer_id}){RESET}")
    print(wrap(row["student_answer"]))
    print(f"{BOLD}Human label{RESET}")
    print(f"    {gold}\n")

    for cond in args.conds:
        if args.live and cond in LIVE_CONDS:
            print(f"{DIM}calling the model for condition {cond} ...{RESET}", flush=True)
            rec, seconds = live_prediction(cond, row, args.model)
            note = f"[live call, {seconds:.0f} s]"
        else:
            rec = stored_prediction(REPORTED_RUNS[cond], args.answer_id)
            note = f"[stored run {REPORTED_RUNS[cond]}]"
        show_prediction(cond, rec, gold, descriptions, note)


if __name__ == "__main__":
    main()
