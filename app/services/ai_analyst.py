"""
ИИ-аналитик: формирование промпта и вызов Anthropic Claude.
API-ключ хранится только в .env, никогда не попадает в браузер.
"""

import re

import anthropic

from app.config import settings
from app.models.schemas import CurrencyMeta, HORIZON_LABELS


def build_prompt(currency: CurrencyMeta, horizon: str) -> str:
    horizon_label = HORIZON_LABELS.get(horizon, horizon)
    macro_lines = "\n".join(
        f"  • {m.name}: {m.value} (тренд: {m.trend})"
        for m in currency.macro_indicators
    )
    scenario_lines = "\n".join(
        f"  [{s.probability}%] {s.label}: {s.range_low}–{s.range_high} KZT "
        f"(центр {s.central}) — {s.conditions}"
        for s in currency.scenarios
    )
    ev = currency.expected_value
    delta = round(ev - currency.current_rate, 2)
    delta_str = f"+{delta}" if delta >= 0 else str(delta)

    return f"""Ты — старший валютный аналитик. Дай структурированный прогноз курса {currency.code}/KZT на горизонт {horizon_label}.

ТЕКУЩИЕ ДАННЫЕ (актуальны на момент запроса):
Текущий курс: {currency.current_rate} KZT
Изменение за 7 дней: {currency.rate_change_7d:+.2f} KZT
Математическое ожидание: {ev} KZT ({delta_str} KZT к текущему)

МАКРОЭКОНОМИЧЕСКИЕ ИНДИКАТОРЫ:
{macro_lines}

СЦЕНАРИИ ПРОГНОЗА:
{scenario_lines}

ЗАДАЧА:
Напиши профессиональный аналитический отчёт на русском языке, используя строго следующую структуру:

**Макроэкономический фон**
[2-3 абзаца о текущей ситуации с конкретными цифрами из данных выше]

**Анализ сценариев**
[Краткий разбор каждого из 6 сценариев с указанием ключевых триггеров]

**Ключевые риски**
[3-5 конкретных риска с пороговыми значениями]

===ЗАКЛЮЧЕНИЕ===

**Математическое ожидание**
[Одно предложение: взвешенная оценка {ev} KZT с интерпретацией]

**Вывод для инвестора**
[2-3 предложения о практических выводах]

**Рекомендация**
[Конкретное действие: что делать с валютой на горизонт {horizon_label}]

Используй конкретные цифры. Не добавляй дисклеймеры внутри текста."""


def extract_expected_rate(text: str) -> float | None:
    patterns = [
        r"[Мм]атематическое\s+ожидание[:\s]+(\d[\d\s]*[.,]\d+)",
        r"[Оо]жидаемый\s+курс\s*[=:]\s*(\d[\d\s]*[.,]\d+)",
        r"(\d{3,4}[.,]\d{1,2})\s*(?:тенге|KZT|₸)",
    ]
    for pat in patterns:
        m = re.search(pat, text)
        if m:
            try:
                return float(m.group(1).replace(",", ".").replace(" ", ""))
            except ValueError:
                pass
    return None


async def get_analysis(currency: CurrencyMeta, horizon: str) -> tuple[str, str]:
    client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
    prompt = build_prompt(currency, horizon)

    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=2048,
        messages=[{"role": "user", "content": prompt}],
    )
    full_text = message.content[0].text

    if "===ЗАКЛЮЧЕНИЕ===" in full_text:
        parts = full_text.split("===ЗАКЛЮЧЕНИЕ===", 1)
        return parts[0].strip(), parts[1].strip()
    return full_text.strip(), ""
