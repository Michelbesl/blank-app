from app_utils import (
    get_discount_pct_from_target_total,
    get_target_total_from_discount_pct,
    resolve_summary_inputs,
)


def test_target_total_from_discount_percent() -> None:
    assert get_target_total_from_discount_pct(1000.0, 20.0) == 800.0
    assert get_target_total_from_discount_pct(0.0, 20.0) == 0.0
    assert get_target_total_from_discount_pct(1000.0, 0.0) == 1000.0


def test_discount_pct_from_target_total() -> None:
    assert get_discount_pct_from_target_total(1000.0, 800.0) == 20.0
    assert get_discount_pct_from_target_total(1000.0, 1000.0) == 0.0
    assert get_discount_pct_from_target_total(1000.0, 0.0) == 100.0


def test_resolve_summary_inputs_from_target_or_discount() -> None:
    assert resolve_summary_inputs(1000.0, target_total=800.0) == (800.0, 20.0)
    assert resolve_summary_inputs(1000.0, discount_pct=20.0) == (800.0, 20.0)
