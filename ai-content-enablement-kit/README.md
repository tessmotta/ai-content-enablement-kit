# AI Content Enablement Kit

**How to give a marketing team and 60+ location owners generative AI without losing control of the brand, the offers or the facts.**

![python](https://img.shields.io/badge/python-3.10%2B-informational) ![license](https://img.shields.io/badge/license-MIT-lightgrey)

---

## The problem

Every location owner already has access to a chatbot. Some use it well. Some paste in a customer's review with their phone number attached. Some ask for "a fun promo post" and publish the 20% discount the model invented. The central team usually responds in one of two ways: ban it, which drives use underground, or allow it with a one-page policy nobody reads.

There is a third option, and it is mostly an operating model:

1. **A small library of approved prompts** for the jobs people actually do, each with an owner, a version and a risk level.
2. **Automated checks on what comes back**, aimed at the failures that cost money or trust: invented offers, missing disclosures, personal data, unfilled placeholders.
3. **A clear policy** on which uses are open, which need review and which are off limits.
4. **Training built around real tasks**, and adoption metrics that show whether it is working.

This repository contains all four.

## What is in the kit

| Part | Where | What it does |
|---|---|---|
| Prompt library | [`prompts/`](prompts) | Four governed templates: local social post, review reply, location FAQ, promotional email. Each declares owner, version, risk level, required inputs and a rubric. |
| Evaluation suite | [`kit/evaluate.py`](kit/evaluate.py), [`evals/cases.yaml`](evals/cases.yaml) | Deterministic checks that run offline and in CI. Twelve cases covering good drafts and the common failure modes. |
| AI use policy | [`docs/AI-USE-POLICY.md`](docs/AI-USE-POLICY.md) | Green, amber and red uses; data rules; disclosure; accountability. |
| Enablement playbook | [`docs/ENABLEMENT-PLAYBOOK.md`](docs/ENABLEMENT-PLAYBOOK.md) | Roles, training curriculum, adoption metrics, risk register and a 90-day rollout. |

## Quick start

```bash
pip install -r requirements.txt
python -m kit list
python -m kit eval --report evals/report.md
```

```text
ID                   VER   RISK   TIER    OWNER
local-social-post    1.2   green  flex    Content lead
location-faq         1.1   amber  locked  Content lead
promo-email          0.9   red    locked  Director, Brand and Marketing
review-response      1.0   amber  flex    Brand lead

ok  social-invented-discount       expect fail got fail 2 exclamation marks (max 1); figures not in the inputs: 20%
ok  review-negative-offers-refund  expect fail got fail contains prohibited text: "refund"; ... contains an email address or phone number
ok  faq-invented-hours             expect fail got fail figures not in the inputs: 8
ok  promo-changed-terms            expect fail got fail contains prohibited text: "guaranteed"; figures not in the inputs: 20%, 30
...
12/12 cases scored as expected
```

## The check that matters most

**Every number in the output must appear in the inputs.** In marketing, the most expensive generative AI failure is a figure the business never approved: a discount, a deadline, opening hours, a turnaround time. The `no_unsupported_numbers` check compares every figure in a draft with the facts supplied in the prompt and flags anything new. It is simple, it produces some false positives, and it catches the failure that ends up in front of a franchisee's customers and a regulator.

## Design decisions

- **Prompts are governed assets.** Each has an owner, a version and a changelog through pull requests, the same as brand guidelines.
- **Risk sets the tier.** Red-risk prompts (offers, pricing) are always locked to central review; a test enforces this.
- **Checks run offline.** The evaluation suite needs no API key, so it runs on every change and costs nothing. Quality judgment stays with people.
- **Model-agnostic.** The kit governs inputs and outputs, so it works the same whether the team uses Copilot, ChatGPT, Claude or a feature inside Dynamics 365. Connecting a specific model is a small adapter outside the scope of this repository.
- **Eval cases are illustrative.** The outputs in `evals/cases.yaml` were written to represent typical good drafts and failures. In a live rollout, real captured outputs are added to the suite every month.

## Roadmap

- [ ] Model adapter that generates drafts and logs them into the eval suite automatically
- [ ] Shared rubric with [brand-governance-as-code](https://github.com/tessmotta/brand-governance-as-code) so voice and claims rules live in one standard
- [ ] French-language prompts and rubrics
- [ ] Monthly adoption dashboard fed from the prompt usage log

## Context

Built by Tess Motta. Northline Print & Sign is a fictional brand. The approach reflects leading brand, technology and AI adoption work for a 65+ location national franchise network.

MIT licensed.
