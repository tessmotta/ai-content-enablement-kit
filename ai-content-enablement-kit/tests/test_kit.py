import pytest

from kit.cli import run_suite
from kit.evaluate import evaluate
from kit.library import load, load_all


def test_every_prompt_loads_and_has_owner_and_risk():
    prompts = load_all()
    assert len(prompts) >= 4
    for p in prompts:
        assert p.owner and p.risk in {"green", "amber", "red"}
        assert p.tier in {"locked", "flex", "local"}


def test_red_risk_prompts_are_locked():
    for p in load_all():
        if p.risk == "red":
            assert p.tier == "locked"


def test_render_requires_inputs():
    with pytest.raises(ValueError, match="missing required"):
        load("local-social-post").render({"location": "Northline Print & Sign Queen West"})


def test_render_applies_defaults_and_derived_fields():
    text = load("local-social-post").render(
        {"location": "Northline Print & Sign Queen West", "topic": "x", "details": "y"})
    assert "instagram" in text


def test_invented_figure_is_caught():
    p = load("promo-email")
    ev = evaluate(p, {"offer": "15% off banners", "audience": "Alberta"},
                  "Save 25% at participating locations. Unsubscribe.")
    assert not ev.passed and any("25%" in f for f in ev.failures)


def test_location_short_name_required_in_social():
    p = load("local-social-post")
    inputs = {"location": "Northline Print & Sign Glebe", "topic": "t", "details": "d"}
    assert evaluate(p, inputs, "New stock in at the Glebe. #Northline").passed
    assert not evaluate(p, inputs, "New stock in. #Northline").passed


def test_eval_suite_agrees_with_expectations():
    rows = run_suite()
    mismatches = [r["id"] for r in rows if not r["agree"]]
    assert not mismatches, mismatches
