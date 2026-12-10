# Enablement playbook

The policy says what is allowed. This playbook covers how to get a central marketing team and 60+ location owners using generative AI well, and how to tell whether it is working.

## Goals for the first two quarters

1. Locations publish more local content, at a higher first-pass brand compliance rate.
2. The central team spends less time on first drafts and more on strategy and review.
3. No published content contains an invented offer, price or fact.

Goal 3 is the constraint the other two operate within.

## Roles

| Role | Responsibilities | Time |
|---|---|---|
| Director, Brand and Marketing | Sponsor; owns policy and red-tier prompts; reports to leadership | 2 h/month |
| Content lead | Owns green and amber prompts; reviews eval failures; runs training | 4 h/week during rollout |
| Marketing technology lead | Approved tools, account settings, CI for evals, usage logging | 2 h/week |
| Location champions (one per region) | First line of support; collect real examples for the eval suite | 1 h/week |
| Location owners | Use the library; follow the policy | As needed |

## Training curriculum

Three sessions of 45 minutes, delivered live by region and recorded. Every exercise uses the location's own content.

**Session 1: Drafting with the library.** What the tool is good and bad at. Using the local social post prompt with your own upcoming event. Editing the draft. Spotting invented details.

**Session 2: Customer-facing replies.** Using the review reply prompt on three of your own recent reviews: one positive, one mixed, one negative. When to stop and call the customer.

**Session 3: Checking your work.** The facts-and-figures check. Reading the brand linter output. What to do when something goes wrong.

Completion is tracked, and access to amber prompts follows Session 2.

## Adoption metrics

| Metric | Source | Why it matters | 6-month target |
|---|---|---|---|
| Locations using the library at least monthly | Usage log | Reach | 75% |
| Local posts per location per month | Social scheduler | Output | +40% from baseline |
| Brand first-pass rate on AI-assisted content | Brand linter | Quality | At or above non-AI content |
| Eval suite agreement | CI | Guardrail health | 100% on every change |
| Invented offers or figures published | Incident log | Safety | Zero |
| Central team hours on first drafts | Time tracking sample | Efficiency | Down 30% |

**Reading the metrics together.** Usage rising while first-pass rate falls means training needs work. Usage flat while the central team is still drafting means the library does not match real tasks; interview the champions.

## Risk register

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| Model invents an offer or price that gets published | Medium | High | Red tier for offers; unsupported-number check; training session 3 |
| Customer personal data pasted into a public tool | Medium | High | Data rules; approved accounts with training opt-out; review reply prompt excludes personal details |
| Brand voice drifts toward generic AI tone | High | Medium | Voice rules in rubric and brand linter; quarterly sample review |
| Locations avoid the library and use tools informally | Medium | Medium | Make the library the easiest option; champions; library built from real requests |
| Over-reliance: staff stop checking facts | Medium | High | Accountability rule in policy; spot audits |
| Vendor changes model behaviour | High | Low to medium | Eval suite rerun on any vendor model change |

## 90-day rollout

**Days 1 to 30: build.** Agree policy with leadership and legal. Write the first four prompts with three pilot locations. Capture 30 real outputs for the eval suite. Set up approved accounts.

**Days 31 to 60: pilot.** Ten locations across regions use green and amber prompts. Weekly 20-minute check-in with champions. Add failures to the eval suite. Adjust rubrics.

**Days 61 to 90: scale.** Training sessions by region. Library opens to all locations. First monthly adoption report to leadership with a recommendation on next prompts to build.

## What I would bring to leadership at day 90

- Adoption, output and quality against baseline
- Incidents and near misses, with what changed as a result
- The next three use cases ranked by value and risk
- A decision request: whether to extend AI drafting to the national email programme
