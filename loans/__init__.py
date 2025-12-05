from decimal import ROUND_HALF_UP, getcontext

# Global precision for calculations
getcontext().prec = 50 #  needs to be adjusted depending on the requirements
getcontext().rounding = ROUND_HALF_UP
