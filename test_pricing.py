import pytest

from pricing import calculate_discount


def test_standard_tier_no_discount():
    assert calculate_discount(50.0, "standard") == 0.0


def test_silver_tier_above_threshold_applies_bonus():
    assert calculate_discount(120.0, "silver") == 18.0


def test_gold_tier_discount_capped_at_25_percent():
    assert calculate_discount(200.0, "gold") == 50.0


def test_membership_tier_case_insensitive():
    assert calculate_discount(80.0, "GoLd") == 16.0


def test_unknown_membership_tier_defaults_to_standard():
    assert calculate_discount(150.0, "platinum") == 7.5


def test_exactly_100_does_not_receive_bonus_discount():
    assert calculate_discount(100.0, "gold") == 20.0


def test_negative_cart_total_raises_value_error():
    with pytest.raises(ValueError):
        calculate_discount(-10.0, "silver")
