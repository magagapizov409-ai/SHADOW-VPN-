from dataclasses import dataclass

@dataclass(frozen=True)
class Plan:
    code: str
    title: str
    price_rub: int
    duration_days: int
    countries: int

PLANS = {
    "standard_month": Plan("standard_month", "STANDARD · 1 месяц", 130, 30, 5),
    "premium_month": Plan("premium_month", "PREMIUM · 1 месяц", 180, 30, 10),
    "standard_year": Plan("standard_year", "STANDARD · 1 год", 1000, 365, 5),
    "standard_two_years": Plan("standard_two_years", "STANDARD · 2 года", 2000, 730, 5),
}
EXTRA_MEMBER_PRICE_RUB = 15
SUPPORTED_CLIENTS = ("Happ", "INCY")
