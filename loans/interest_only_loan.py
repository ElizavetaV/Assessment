from decimal import Decimal

from loans.loan import Loan


class InterestOnlyLoan(Loan):

    def monthly_payment(self):
        return self.principal * self.monthly_rate

    def amortization_schedule(self):
        monthly_payment = self.monthly_payment()
        return [
            {
                'month': i,
                'payment': monthly_payment,
                'interest': monthly_payment,
                'principal': Decimal(0),
                'balance': self.principal,
            }
            for i in range(1, int(self.term) + 1)]

    def balance_at(self, month):
        if month < 0:
            raise ValueError("Month cannot be negative")
        elif month > self.term:
            return 0  # assuming balance is fully repayable at the end of the loan
        else:
            return self.principal
