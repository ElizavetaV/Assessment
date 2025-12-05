from abc import ABC, abstractmethod
from decimal import Decimal


class Loan(ABC):
    def __init__(self, principal: Decimal, term: Decimal, annual_rate: Decimal):
        self.principal = Decimal(principal)
        self.term = Decimal(term)
        self.annual_rate = Decimal(annual_rate)
        self.monthly_rate = self.annual_rate / Decimal('12')

    @abstractmethod
    def monthly_payment(self) -> Decimal:
        pass

    @abstractmethod
    def amortization_schedule(self):
        """
        Returns a list of dictionaries like:
        [
            {
                'month': int,
                'payment': Decimal,
                'interest': Decimal,
                'principal': Decimal,
                'balance': Decimal
            },
            ...
        ]
        """
        pass

    @abstractmethod
    def balance_at(self, month: int) -> Decimal:
        pass

    def rounded_amortization_schedule(self):
        """Return amortization schedule rounded to two decimals."""
        schedule = self.amortization_schedule()
        two_places = Decimal('0.01')

        return [
            {
                'month': payment['month'],
                'payment': payment['payment'].quantize(two_places),
                'interest': payment['interest'].quantize(two_places),
                'principal': payment['principal'].quantize(two_places),
                'balance': payment['balance'].quantize(two_places),
            }
            for payment in schedule
        ]
