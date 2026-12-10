"""Command line entry point.

    python -m kit list                                   # the prompt library
    python -m kit render local-social-post --set location="..." --set topic="..." --set details="..."
    python -m kit eval                                   # run the evaluation suite
    python -m kit eval --report evals/report.md
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import yaml

from .evaluate import evaluate
from .library import load, load_all

CASES = Path(__file__).resolve().parent.parent / "evals" / "cases.yaml"


def cmd_list() -> int:
    print(f"{'ID':<20} {'VER':<5} {'RISK':<6} {'TIER':<7} OWNER")
    for p in load_all():
        print(f"{p.id:<20} {p.version:<5} {p.risk:<6} {p.tier:<7} {p.owner}")
    return 0


def cmd_render(prompt_id: str, pairs: list[str]) -> int:
    values = dict(pair.split("=", 1) for pair in pairs)
    print(load(prompt_id).render(values))
    return 0


def run_suite(cases_path: Path = CASES) -> list[dict]:
    cases = yaml.safe_load(cases_path.read_text(encoding="utf-8"))
    rows = []
    for case in cases:
        prompt = load(case["prompt"])
        ev = evaluate(prompt, case["inputs"], case["output"])
        got = "pass" if ev.passed else "fail"
        rows.append({"id": case["id"], "prompt": case["prompt"], "expect": case["expect"],
                     "got": got, "agree": got == case["expect"], "failures": ev.failures,
                     "why": case.get("why", "")})
    return rows


def to_markdown(rows: list[dict]) -> str:
    by_prompt = defaultdict(list)
    for r in rows:
        by_prompt[r["prompt"]].append(r)
    agree = sum(r["agree"] for r in rows)
    out = ["# Evaluation report", "",
           f"**{agree} of {len(rows)} cases** scored as expected.", "",
           "| Prompt | Cases | Expected to pass | Caught failures | Rubric agreement |", "|---|---|---|---|---|"]
    for pid, rs in sorted(by_prompt.items()):
        exp_fail = [r for r in rs if r["expect"] == "fail"]
        caught = sum(r["got"] == "fail" for r in exp_fail)
        out.append(f"| {pid} | {len(rs)} | {sum(r['expect'] == 'pass' for r in rs)} | "
                   f"{caught} of {len(exp_fail)} | {round(100 * sum(r['agree'] for r in rs) / len(rs))}% |")
    out += ["", "## Cases", "", "| Case | Expected | Result | Rubric findings |", "|---|---|---|---|"]
    for r in rows:
        mark = r["got"] + ("" if r["agree"] else " **(mismatch)**")
        out.append(f"| {r['id']} | {r['expect']} | {mark} | {'; '.join(r['failures']) or 'none'} |")
    return "\n".join(out) + "\n"


def cmd_eval(report: str | None) -> int:
    rows = run_suite()
    for r in rows:
        status = "ok " if r["agree"] else "XX "
        detail = "; ".join(r["failures"]) or "clean"
        print(f"{status} {r['id']:<30} expect {r['expect']:<4} got {r['got']:<4} {detail}")
    agree = sum(r["agree"] for r in rows)
    print(f"\n{agree}/{len(rows)} cases scored as expected")
    if report:
        Path(report).write_text(to_markdown(rows), encoding="utf-8")
    return 0 if agree == len(rows) else 1


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="kit")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("list")
    r = sub.add_parser("render")
    r.add_argument("prompt_id")
    r.add_argument("--set", action="append", default=[], metavar="NAME=VALUE")
    e = sub.add_parser("eval")
    e.add_argument("--report")
    args = ap.parse_args(argv)
    if args.cmd == "list":
        return cmd_list()
    if args.cmd == "render":
        return cmd_render(args.prompt_id, args.set)
    return cmd_eval(args.report)


if __name__ == "__main__":
    raise SystemExit(main())
