"""Beginner-friendly finance calculations.

All rates are percentages. Time is in years unless a function says otherwise.
The functions return unrounded floating-point values; round only for display.
"""

from __future__ import annotations


def _non_negative(name: str, value: float) -> float:
    value = float(value)
    if value < 0:
        raise ValueError(f"{name} must be non-negative")
    return value


def simple_interest(principal: float, annual_rate: float, years: float) -> float:
    """Return simple interest: P * r * t / 100."""
    p = _non_negative("principal", principal)
    r = _non_negative("annual_rate", annual_rate)
    t = _non_negative("years", years)
    return p * r * t / 100


def compound_amount(
    principal: float,
    annual_rate: float,
    years: float,
    compounds_per_year: int = 1,
) -> float:
    """Return the maturity amount with periodic compounding."""
    p = _non_negative("principal", principal)
    r = _non_negative("annual_rate", annual_rate)
    t = _non_negative("years", years)
    if not isinstance(compounds_per_year, int) or compounds_per_year <= 0:
        raise ValueError("compounds_per_year must be a positive integer")
    return p * (1 + r / (100 * compounds_per_year)) ** (compounds_per_year * t)


def compound_interest(
    principal: float,
    annual_rate: float,
    years: float,
    compounds_per_year: int = 1,
) -> float:
    """Return compound interest earned, excluding the original principal."""
    return compound_amount(principal, annual_rate, years, compounds_per_year) - float(principal)


def loan_emi(principal: float, annual_rate: float, years: float) -> float:
    """Return monthly EMI for a fixed-rate loan with monthly repayments."""
    p = _non_negative("principal", principal)
    annual = _non_negative("annual_rate", annual_rate)
    t = _non_negative("years", years)
    if t == 0:
        raise ValueError("years must be greater than zero")
    months = int(round(t * 12))
    if months <= 0:
        raise ValueError("loan tenure must be at least one month")
    monthly_rate = annual / (12 * 100)
    if monthly_rate == 0:
        return p / months
    factor = (1 + monthly_rate) ** months
    return p * monthly_rate * factor / (factor - 1)


def present_value(future_amount: float, annual_rate: float, years: float) -> float:
    """Return present value using annual compounding."""
    fv = _non_negative("future_amount", future_amount)
    rate = _non_negative("annual_rate", annual_rate)
    t = _non_negative("years", years)
    return fv / (1 + rate / 100) ** t


def future_value(present_amount: float, annual_rate: float, years: float) -> float:
    """Return future value using annual compounding."""
    pv = _non_negative("present_amount", present_amount)
    rate = _non_negative("annual_rate", annual_rate)
    t = _non_negative("years", years)
    return pv * (1 + rate / 100) ** t


def current_ratio(current_assets: float, current_liabilities: float) -> float:
    """Return current assets divided by current liabilities."""
    assets = _non_negative("current_assets", current_assets)
    liabilities = _non_negative("current_liabilities", current_liabilities)
    if liabilities == 0:
        raise ValueError("current_liabilities must be greater than zero")
    return assets / liabilities


def debt_to_equity(total_debt: float, total_equity: float) -> float:
    """Return total debt divided by total equity."""
    debt = _non_negative("total_debt", total_debt)
    equity = _non_negative("total_equity", total_equity)
    if equity == 0:
        raise ValueError("total_equity must be greater than zero")
    return debt / equity


def net_profit_margin(net_profit: float, revenue: float) -> float:
    """Return net profit margin as a percentage of revenue."""
    profit = float(net_profit)
    sales = _non_negative("revenue", revenue)
    if sales == 0:
        raise ValueError("revenue must be greater than zero")
    return profit / sales * 100
