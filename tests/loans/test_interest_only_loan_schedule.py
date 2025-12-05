from decimal import Decimal

import pytest

from loans.interest_only_loan import InterestOnlyLoan  # adjust import path

PRINCIPAL = Decimal("1000")
TERM = 12
HALF_TERM = 6
ANNUAL_RATE = Decimal("0.05")


def test_monthly_payment():
    loan = InterestOnlyLoan(PRINCIPAL, TERM, ANNUAL_RATE)
    payment = loan.monthly_payment()
    r = ANNUAL_RATE / Decimal("12")
    expected = PRINCIPAL * r
    assert payment == expected
    assert isinstance(payment, Decimal)


def test_balance_at():
    loan = InterestOnlyLoan(PRINCIPAL, TERM, ANNUAL_RATE)

    # balance stays constant
    assert loan.balance_at(0) == PRINCIPAL
    assert loan.balance_at(HALF_TERM) == PRINCIPAL
    assert loan.balance_at(TERM) == PRINCIPAL

    # month > term -> balance = 0 (assume fully repayable after term)
    assert loan.balance_at(TERM + 1) == 0

    # negative month -> raises ValueError
    with pytest.raises(ValueError):
        loan.balance_at(-1)


def test_amortization_schedule_structure():
    loan = InterestOnlyLoan(PRINCIPAL, TERM, ANNUAL_RATE)
    schedule = loan.amortization_schedule()

    assert len(schedule) == TERM

    first = schedule[0]
    assert first['month'] == 1
    assert first['principal'] == 0
    assert first['balance'] == PRINCIPAL
    assert first['payment'] == first['interest']  # interest-only, payment = interest

    last = schedule[-1]
    assert list(last.keys()) == ['month', 'payment', 'interest', 'principal', 'balance']
    assert last['month'] == TERM
    assert last['balance'] == PRINCIPAL


def test_amortization_schedule_month_6_exact_values():
    loan = InterestOnlyLoan(PRINCIPAL, TERM, ANNUAL_RATE)
    schedule = loan.amortization_schedule()

    # Check month 6
    month_6 = schedule[5]  # index 5 = month 6
    expected = {
        'month': 6,
        'payment': Decimal('4.1666666666666666666666666666666666666666666666667'),
        'interest': Decimal('4.1666666666666666666666666666666666666666666666667'),
        'principal': Decimal('0'),
        'balance': Decimal('1000')
    }

    for key in expected:
        assert month_6[key] == expected[key]
