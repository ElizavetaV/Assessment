from decimal import Decimal

import pytest

from loans.fixed_rate_loan import FixedRateLoan  # adjust import path

PRINCIPAL = Decimal("1000")
TERM = 12
HALF_TERM = 6
ANNUAL_RATE = Decimal("0.05")


def test_monthly_payment_value():
    loan = FixedRateLoan(PRINCIPAL, TERM, ANNUAL_RATE)
    payment = loan.monthly_payment()
    r = ANNUAL_RATE / Decimal("12")
    n = TERM
    expected = (PRINCIPAL * r) / (1 - ((1 + r) ** (-n)))
    assert payment == expected
    assert isinstance(payment, Decimal)


def test_balance_at():
    loan = FixedRateLoan(PRINCIPAL, TERM, ANNUAL_RATE)

    # month 0 -> balance should be principal
    assert loan.balance_at(0) == PRINCIPAL

    # month < TERM -> balance > 0
    assert loan.balance_at(HALF_TERM) > 0

    # month = term -> balance = 0
    assert abs(loan.balance_at(TERM)) < Decimal("1E-12")

    # month > term -> balance = 0
    assert loan.balance_at(TERM + 1) == 0

    # negative month -> raises ValueError
    with pytest.raises(ValueError):
        loan.balance_at(-1)


def test_amortization_schedule_month_10_exact_values():
    loan = FixedRateLoan(PRINCIPAL, TERM, ANNUAL_RATE)
    schedule = loan.amortization_schedule()

    month_10 = schedule[9]  # month 10 is index 9

    expected = {
        'month': 10,
        'payment': Decimal('85.607481788467114547099024077535540148657368414910'),
        'interest': Decimal('1.0612376182480170726893118972250903900865857050566'),
        'principal': Decimal('84.546244170219097474409712180310449758570782709853'),
        'balance': Decimal('170.15078420930499997102514315371124386220978650259')
    }

    for key in expected:
        assert month_10[key] == expected[key]

