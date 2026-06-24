"""Тесты сервиса прогнозов."""

import pytest
from app.services.macro import get_currency, get_all_currencies
from app.models.schemas import ForecastScenario


def test_all_currencies_loaded():
    currencies = get_all_currencies()
    assert set(currencies.keys()) == {"USD", "EUR", "RUB", "CNY", "GBP", "TRY"}


def test_probabilities_sum_to_100():
    for code, meta in get_all_currencies().items():
        total = sum(s.probability for s in meta.scenarios)
        assert 98 <= total <= 102, f"{code}: probabilities sum to {total}"


def test_scenario_ranges_ordered():
    for code, meta in get_all_currencies().items():
        for s in meta.scenarios:
            assert s.range_low < s.range_high, f"{code}/{s.id}: range_low >= range_high"


def test_scenario_central():
    s = ForecastScenario(id="s3", label="Test", probability=35, range_low=500, range_high=520, conditions="test")
    assert s.central == 510.0


def test_six_scenarios_per_pair():
    for code, meta in get_all_currencies().items():
        assert len(meta.scenarios) == 6, f"{code}: expected 6 scenarios, got {len(meta.scenarios)}"


def test_get_currency_case_insensitive():
    assert get_currency("usd") is not None
    assert get_currency("USD") is not None
    assert get_currency("XYZ") is None


def test_expected_value_calculated():
    meta = get_currency("USD")
    ev = meta.expected_value
    assert 400 < ev < 700, f"USD EV out of range: {ev}"
