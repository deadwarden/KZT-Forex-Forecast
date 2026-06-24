"""Тесты ИИ-аналитика (без реальных API-запросов)."""

import pytest
from app.services.ai_analyst import build_prompt, extract_expected_rate
from app.services.macro import get_currency


def test_build_prompt_contains_currency():
    usd = get_currency("USD")
    prompt = build_prompt(usd, "1m")
    assert "USD/KZT" in prompt
    assert "1 месяц" in prompt
    assert "===ЗАКЛЮЧЕНИЕ===" in prompt


def test_build_prompt_has_all_scenarios():
    usd = get_currency("USD")
    prompt = build_prompt(usd, "3m")
    for s in usd.scenarios:
        assert s.label in prompt


def test_extract_expected_rate_simple():
    text = "Математическое ожидание: 512.45 тенге"
    rate = extract_expected_rate(text)
    assert rate == 512.45


def test_extract_expected_rate_none():
    text = "Нет числового значения в этом тексте"
    assert extract_expected_rate(text) is None


def test_extract_expected_rate_with_comma():
    text = "Ожидаемый курс = 510,50 KZT"
    rate = extract_expected_rate(text)
    assert rate == 510.50
