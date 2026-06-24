"""
Статические макроэкономические данные + текущие курсы.
Обновляются планировщиком каждые 6 часов.
"""

from app.models.schemas import CurrencyMeta, ForecastScenario, MacroIndicator

_STATIC_DATA: dict[str, CurrencyMeta] = {
    "USD": CurrencyMeta(
        code="USD", name="Доллар США", flag="🇺🇸",
        current_rate=510.0, rate_change_7d=+3.2,
        macro_indicators=[
            MacroIndicator(name="Нефть Brent",         value="$72.4/барр.",     trend="down"),
            MacroIndicator(name="Ставка ФРС",          value="4.25%",           trend="neutral"),
            MacroIndicator(name="Ставка НБ РК",        value="15.25%",          trend="down"),
            MacroIndicator(name="Инфляция США (CPI)",  value="3.1%",            trend="down"),
            MacroIndicator(name="Инфляция РК",         value="8.7%",            trend="down"),
            MacroIndicator(name="Резервы НБ РК",       value="$34.2 млрд",      trend="neutral"),
        ],
        scenarios=[
            ForecastScenario(id="s1", label="Сильное укрепление тенге",   probability=7,  range_low=450, range_high=478,
                conditions="Нефть >$90, ужесточение НБ РК до 16.5%, мощный приток нефтедолларов"),
            ForecastScenario(id="s2", label="Умеренное укрепление тенге", probability=17, range_low=478, range_high=498,
                conditions="Нефть $80–90, снижение инфляции РК, стабильность ФРС"),
            ForecastScenario(id="s3", label="Базовый (стабильность)",     probability=35, range_low=498, range_high=525,
                conditions="Нефть $65–80, НБ РК держит ставку, без внешних шоков"),
            ForecastScenario(id="s4", label="Умеренное ослабление тенге", probability=21, range_low=525, range_high=560,
                conditions="Нефть $55–65, отток капитала из EM, начало снижения ставки НБ РК"),
            ForecastScenario(id="s5", label="Значительное ослабление",    probability=13, range_low=560, range_high=612,
                conditions="Нефть <$55, рецессия в США, широкий выход из активов EM"),
            ForecastScenario(id="s6", label="Хвостовой риск / кризисный", probability=7,  range_low=612, range_high=720,
                conditions="Геополитический шок, санкционное давление, обвал нефти ниже $40"),
        ],
    ),

    "EUR": CurrencyMeta(
        code="EUR", name="Евро", flag="🇪🇺",
        current_rate=552.0, rate_change_7d=+1.8,
        macro_indicators=[
            MacroIndicator(name="EUR/USD",               value="1.082",          trend="neutral"),
            MacroIndicator(name="Ставка ЕЦБ",           value="3.00%",          trend="down"),
            MacroIndicator(name="Инфляция ЕС (HICP)",   value="2.4%",           trend="down"),
            MacroIndicator(name="ВВП еврозоны",         value="+0.4% кв/кв",    trend="neutral"),
            MacroIndicator(name="Нефть Brent",          value="$72.4/барр.",    trend="down"),
            MacroIndicator(name="Ставка НБ РК",         value="15.25%",         trend="down"),
        ],
        scenarios=[
            ForecastScenario(id="s1", label="Сильное укрепление тенге",   probability=7,  range_low=488, range_high=518,
                conditions="Нефть >$90, укрепление тенге, снижение ставки ЕЦБ"),
            ForecastScenario(id="s2", label="Умеренное укрепление тенге", probability=17, range_low=518, range_high=540,
                conditions="Нефть $80–90, замедление экономики ЕС, стабилизация EUR/USD"),
            ForecastScenario(id="s3", label="Базовый (стабильность)",     probability=35, range_low=540, range_high=568,
                conditions="Нефть $65–80, умеренный рост ЕС, EUR/USD в диапазоне 1.06–1.10"),
            ForecastScenario(id="s4", label="Умеренное ослабление тенге", probability=21, range_low=568, range_high=608,
                conditions="Нефть $55–65, укрепление EUR, ослабление нефтяных доходов РК"),
            ForecastScenario(id="s5", label="Значительное ослабление",    probability=13, range_low=608, range_high=664,
                conditions="Нефть <$55, рост EUR >1.15, геополитическая напряжённость"),
            ForecastScenario(id="s6", label="Хвостовой риск / кризисный", probability=7,  range_low=664, range_high=780,
                conditions="Энергетический кризис в ЕС, резкий рост EUR, обвал тенге"),
        ],
    ),

    "RUB": CurrencyMeta(
        code="RUB", name="Российский рубль", flag="🇷🇺",
        current_rate=5.75, rate_change_7d=-0.08,
        macro_indicators=[
            MacroIndicator(name="USD/RUB",             value="88.7",           trend="up"),
            MacroIndicator(name="Ставка ЦБ РФ",        value="21.0%",          trend="neutral"),
            MacroIndicator(name="Инфляция России",     value="9.2%",           trend="up"),
            MacroIndicator(name="Нефть Urals",         value="$61.8/барр.",    trend="down"),
            MacroIndicator(name="Товарооборот РК–РФ",  value="$2.1 млрд/мес.",trend="up"),
            MacroIndicator(name="Статус санкций",      value="Активные",       trend="neutral"),
        ],
        scenarios=[
            ForecastScenario(id="s1", label="Сильное укрепление тенге",   probability=7,  range_low=4.90, range_high=5.25,
                conditions="Urals >$80, укрепление рубля, рост торговли РК–РФ"),
            ForecastScenario(id="s2", label="Умеренное укрепление тенге", probability=17, range_low=5.25, range_high=5.60,
                conditions="Urals $70–80, снижение ставки ЦБ РФ, стабилизация рубля"),
            ForecastScenario(id="s3", label="Базовый (стабильность)",     probability=35, range_low=5.60, range_high=5.92,
                conditions="Urals $55–70, USD/RUB в диапазоне 85–95, без новых санкций"),
            ForecastScenario(id="s4", label="Умеренное ослабление тенге", probability=21, range_low=5.92, range_high=6.35,
                conditions="Urals $45–55, ослабление рубля, рост инфляционного давления"),
            ForecastScenario(id="s5", label="Значительное ослабление",    probability=13, range_low=6.35, range_high=6.95,
                conditions="Urals <$45, USD/RUB >110, усиление санкций, ослабление тенге"),
            ForecastScenario(id="s6", label="Хвостовой риск / кризисный", probability=7,  range_low=6.95, range_high=9.00,
                conditions="Вторичные санкции против РК, коллапс рубля, кризис торговли"),
        ],
    ),

    "CNY": CurrencyMeta(
        code="CNY", name="Китайский юань", flag="🇨🇳",
        current_rate=70.2, rate_change_7d=+0.5,
        macro_indicators=[
            MacroIndicator(name="USD/CNY",               value="7.28",           trend="up"),
            MacroIndicator(name="Ставка PBOC (1Y LPR)",  value="3.10%",          trend="down"),
            MacroIndicator(name="ВВП Китая",             value="+5.1% г/г",      trend="neutral"),
            MacroIndicator(name="Экспорт КНР",           value="+8.7% г/г",      trend="up"),
            MacroIndicator(name="Нефть Brent",           value="$72.4/барр.",    trend="down"),
            MacroIndicator(name="Товарооборот РК–КНР",   value="$1.8 млрд/мес.",trend="up"),
        ],
        scenarios=[
            ForecastScenario(id="s1", label="Сильное укрепление тенге",   probability=7,  range_low=61.0, range_high=65.0,
                conditions="Нефть >$90, укрепление юаня, рост китайского импорта из РК"),
            ForecastScenario(id="s2", label="Умеренное укрепление тенге", probability=17, range_low=65.0, range_high=69.0,
                conditions="Нефть $80–90, стимулирование экономики КНР, рост торговли"),
            ForecastScenario(id="s3", label="Базовый (стабильность)",     probability=35, range_low=69.0, range_high=72.0,
                conditions="USD/CNY 7.1–7.4, нефть $65–80, стабильный товарооборот"),
            ForecastScenario(id="s4", label="Умеренное ослабление тенге", probability=21, range_low=72.0, range_high=77.0,
                conditions="Ослабление тенге, USD/CNY >7.4, снижение спроса КНР на нефть"),
            ForecastScenario(id="s5", label="Значительное ослабление",    probability=13, range_low=77.0, range_high=85.0,
                conditions="Замедление экономики КНР, девальвация юаня, ослабление тенге"),
            ForecastScenario(id="s6", label="Хвостовой риск / кризисный", probability=7,  range_low=85.0, range_high=100.0,
                conditions="Торговая война США–КНР, коллапс юаня, кризис EM"),
        ],
    ),

    "GBP": CurrencyMeta(
        code="GBP", name="Британский фунт", flag="🇬🇧",
        current_rate=648.0, rate_change_7d=+2.1,
        macro_indicators=[
            MacroIndicator(name="GBP/USD",               value="1.271",          trend="neutral"),
            MacroIndicator(name="Ставка Банка Англии",   value="4.75%",          trend="down"),
            MacroIndicator(name="Инфляция UK (CPI)",     value="2.8%",           trend="down"),
            MacroIndicator(name="ВВП UK",                value="+0.3% кв/кв",    trend="neutral"),
            MacroIndicator(name="Нефть Brent",           value="$72.4/барр.",    trend="down"),
            MacroIndicator(name="Ставка НБ РК",          value="15.25%",         trend="down"),
        ],
        scenarios=[
            ForecastScenario(id="s1", label="Сильное укрепление тенге",   probability=7,  range_low=572, range_high=608,
                conditions="Нефть >$90, укрепление тенге, снижение ставки Банка Англии"),
            ForecastScenario(id="s2", label="Умеренное укрепление тенге", probability=17, range_low=608, range_high=636,
                conditions="Нефть $80–90, замедление UK-инфляции, GBP/USD <1.25"),
            ForecastScenario(id="s3", label="Базовый (стабильность)",     probability=35, range_low=636, range_high=662,
                conditions="GBP/USD 1.24–1.30, нефть $65–80, умеренный рост UK"),
            ForecastScenario(id="s4", label="Умеренное ослабление тенге", probability=21, range_low=662, range_high=706,
                conditions="GBP/USD >1.30, ослабление тенге, рост нефтяных доходов UK"),
            ForecastScenario(id="s5", label="Значительное ослабление",    probability=13, range_low=706, range_high=774,
                conditions="Усиление фунта >1.35, резкое ослабление тенге, отток из EM"),
            ForecastScenario(id="s6", label="Хвостовой риск / кризисный", probability=7,  range_low=774, range_high=908,
                conditions="Кризис EM, коллапс тенге, неожиданное ужесточение Банка Англии"),
        ],
    ),

    "TRY": CurrencyMeta(
        code="TRY", name="Турецкая лира", flag="🇹🇷",
        current_rate=14.8, rate_change_7d=+0.3,
        macro_indicators=[
            MacroIndicator(name="USD/TRY",         value="34.4",           trend="up"),
            MacroIndicator(name="Ставка ЦБ Турции",value="50.0%",          trend="neutral"),
            MacroIndicator(name="Инфляция Турции", value="52.4%",          trend="down"),
            MacroIndicator(name="Дефицит бюджета", value="-5.8% ВВП",      trend="neutral"),
            MacroIndicator(name="Экспорт Турции",  value="$23.1 млрд/мес.",trend="up"),
            MacroIndicator(name="Нефть Brent",     value="$72.4/барр.",    trend="down"),
        ],
        scenarios=[
            ForecastScenario(id="s1", label="Сильное укрепление тенге",   probability=6,  range_low=11.5, range_high=13.0,
                conditions="Обвал лиры >USD/TRY 40, тенге резко укрепляется"),
            ForecastScenario(id="s2", label="Умеренное укрепление тенге", probability=14, range_low=13.0, range_high=14.2,
                conditions="Ускорение дезинфляции в Турции, стабилизация лиры"),
            ForecastScenario(id="s3", label="Базовый (стабильность)",     probability=35, range_low=14.2, range_high=15.4,
                conditions="USD/TRY 33–36, НБ РК держит ставку, умеренное ослабление лиры"),
            ForecastScenario(id="s4", label="Умеренное ослабление тенге", probability=23, range_low=15.4, range_high=17.2,
                conditions="USD/TRY 36–40, ослабление тенге опережает ослабление лиры"),
            ForecastScenario(id="s5", label="Значительное ослабление",    probability=15, range_low=17.2, range_high=20.0,
                conditions="Ослабление тенге >20%, лира удерживается за счёт высоких ставок"),
            ForecastScenario(id="s6", label="Хвостовой риск / кризисный", probability=7,  range_low=20.0, range_high=28.0,
                conditions="Коллапс тенге при одновременной стабилизации лиры"),
        ],
    ),
}

# Live rates (updated by scheduler)
_live_rates: dict[str, float] = {}


def get_all_currencies() -> dict[str, CurrencyMeta]:
    result = {}
    for code, meta in _STATIC_DATA.items():
        if code in _live_rates:
            data = meta.model_dump()
            data["current_rate"] = _live_rates[code]
            result[code] = CurrencyMeta(**data)
        else:
            result[code] = meta
    return result


def get_currency(code: str) -> CurrencyMeta | None:
    currencies = get_all_currencies()
    return currencies.get(code.upper())


def update_live_rate(code: str, rate: float) -> None:
    _live_rates[code.upper()] = rate
