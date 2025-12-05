from decimal import Decimal

from loans.loan import Loan


class TestLoan(Loan):
    def monthly_payment(self) -> Decimal:
        return Decimal("123.456")

    def amortization_schedule(self):
        return [
            {
                'month': 1,
                'payment': Decimal("11.1111"),
                'interest': Decimal("22.2222"),
                'principal': Decimal("33.3355"),
                'balance': Decimal("44.4444"),
            },
        ]

    def balance_at(self, month: int) -> Decimal:
        return Decimal("123.123")


def test_init_converts_inputs_to_decimal():
    loan = TestLoan(1000.11, 12, "0.05")

    assert isinstance(loan.principal, Decimal)
    assert isinstance(loan.term, Decimal)
    assert isinstance(loan.annual_rate, Decimal)
    assert isinstance(loan.monthly_rate, Decimal)

    assert loan.principal.quantize(Decimal("0.01")) == Decimal("1000.11")
    assert loan.term == Decimal("12")
    assert loan.annual_rate == Decimal("0.05")
    assert loan.monthly_rate == Decimal("0.05") / Decimal("12")


def test_rounded_amortization_schedule():
    loan = TestLoan(1000, 12, "0.05")
    rounded = loan.rounded_amortization_schedule()
    expected_rounded = [
        {
            'month': 1,
            'payment': Decimal("11.11"),
            'interest': Decimal("22.22"),
            'principal': Decimal("33.34"),
            'balance': Decimal("44.44"),
        }
    ]
    assert rounded == expected_rounded
