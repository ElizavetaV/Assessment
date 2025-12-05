from loans.loan import Loan


class FixedRateLoan(Loan):

    def monthly_payment(self):
        p = self.principal
        r = self.monthly_rate
        n = self.term
        return (p * r) / (1 - ((1 + r) ** (-n)))

    def amortization_schedule(self):
        schedule = []
        monthly_payment = self.monthly_payment()
        balance = self.principal
        for i in range(1, int(self.term) + 1):
            interest_payment = balance * self.monthly_rate
            principal_payment = monthly_payment - interest_payment
            balance = self.balance_at(i)
            curr_payment = {
                'month': i,
                'payment': monthly_payment,
                'interest': interest_payment,
                'principal': principal_payment,
                'balance': balance,
            }
            schedule.append(curr_payment)
        return schedule

    def balance_at(self, month):
        if month < 0:
            raise ValueError('month cannot be negative')
        elif month > self.term:
            return 0  # assuming loan is repaid
        p = self.principal
        r = self.monthly_rate
        payment = self.monthly_payment()
        cgf = (1 + r) ** month  # compound growth factor
        return p * cgf - payment * (cgf - 1) / r
