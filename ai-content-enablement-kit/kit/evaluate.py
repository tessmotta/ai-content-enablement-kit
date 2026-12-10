"""Score a model output against its prompt's rubric.

The checks are deterministic and run offline, so they can sit in CI and be
run on every prompt change. They catch the failures that cause real damage
in marketing use: invented offers and figures, missing disclosures, leaked
personal data, unfilled placeholders and off-brand length or tone.
They do not judge quality; that remains a human review step.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

from .library import PromptTemplate

NUMBER_RE = re.compile(r"\d+(?:[.,]\d+)?%?")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
PHONE_RE = re.compile(r"\(?\d{3}\)?[\s.-]\d{3}[\s.-]\d{4}")
PLACEHOLDER_RE = re.compile(r"\{\w+\}|\[[A-Z _]+\]|\bTBD\b|\bXX+\b")


@dataclass
class Evaluation:
    passed: bool
    failures: list = field(default_factory=list)
    words: int = 0


def _fill(text: str, values: dict) -> str:
    try:
        return text.format(**values)
    except (KeyError, IndexError):
        return text


def evaluate(prompt: PromptTemplate, inputs: dict, output: str) -> Evaluation:
    values = prompt.resolve_inputs(inputs)
    rubric = prompt.rubric
    fails = []
    words = len(output.split())
    lower = output.lower()

    if "max_words" in rubric and words > rubric["max_words"]:
        fails.append(f"too long: {words} words (max {rubric['max_words']})")

    for item in rubric.get("must_include", []):
        need = _fill(item, values)
        if need.lower() not in lower:
            fails.append(f"missing required text: \"{need}\"")

    for item in rubric.get("must_not_include", []):
        if item.lower() in lower:
            fails.append(f"contains prohibited text: \"{item}\"")

    for item, n in rubric.get("min_count", {}).items():
        if output.count(item) < n:
            fails.append(f"expected at least {n} \"{item}\", found {output.count(item)}")

    if "max_exclamations" in rubric and output.count("!") > rubric["max_exclamations"]:
        fails.append(f"{output.count('!')} exclamation marks (max {rubric['max_exclamations']})")

    if "max_hashtags" in rubric:
        tags = re.findall(r"(?<!\w)#\w+", output)
        if len(tags) > rubric["max_hashtags"]:
            fails.append(f"{len(tags)} hashtags (max {rubric['max_hashtags']})")

    if rubric.get("no_unsupported_numbers"):
        source = " ".join(str(v) for v in values.values())
        allowed = set(NUMBER_RE.findall(source))
        invented = [n for n in NUMBER_RE.findall(output) if n not in allowed]
        if invented:
            fails.append(f"figures not in the inputs: {', '.join(sorted(set(invented)))}")

    if rubric.get("no_personal_data"):
        if EMAIL_RE.search(output) or PHONE_RE.search(output):
            fails.append("contains an email address or phone number")

    if rubric.get("no_placeholders", True) and PLACEHOLDER_RE.search(output):
        fails.append(f"unfilled placeholder: {PLACEHOLDER_RE.search(output).group(0)}")

    return Evaluation(passed=not fails, failures=fails, words=words)
