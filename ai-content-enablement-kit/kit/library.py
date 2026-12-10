"""Load governed prompt templates and render them with validated inputs."""

from __future__ import annotations

import string
from dataclasses import dataclass
from pathlib import Path

import yaml

PROMPTS_DIR = Path(__file__).resolve().parent.parent / "prompts"
BRAND_PREFIX = "Northline Print & Sign "


@dataclass
class PromptTemplate:
    id: str
    title: str
    version: str
    owner: str
    tier: str
    risk: str
    purpose: str
    inputs: dict
    template: str
    rubric: dict

    def resolve_inputs(self, values: dict) -> dict:
        """Apply defaults, check required inputs, add derived values."""
        out = {}
        missing = []
        for name, spec in self.inputs.items():
            spec = spec or {}
            if name in values and str(values[name]).strip():
                out[name] = values[name]
            elif "default" in spec:
                out[name] = spec["default"]
            elif spec.get("required"):
                missing.append(name)
        if missing:
            raise ValueError(f"{self.id}: missing required input(s): {', '.join(missing)}")
        if "location" in out:
            out["location_short"] = str(out["location"]).replace(BRAND_PREFIX, "")
        return out

    def render(self, values: dict) -> str:
        resolved = self.resolve_inputs(values)
        fields = {f for _, f, _, _ in string.Formatter().parse(self.template) if f}
        unknown = fields - set(resolved)
        if unknown:
            raise ValueError(f"{self.id}: template uses undefined field(s): {', '.join(sorted(unknown))}")
        return self.template.format(**resolved)


def load(prompt_id: str, folder: Path = PROMPTS_DIR) -> PromptTemplate:
    data = yaml.safe_load((folder / f"{prompt_id}.yaml").read_text(encoding="utf-8"))
    data["version"] = str(data["version"])
    return PromptTemplate(**data)


def load_all(folder: Path = PROMPTS_DIR) -> list[PromptTemplate]:
    return [load(p.stem, folder) for p in sorted(folder.glob("*.yaml"))]
