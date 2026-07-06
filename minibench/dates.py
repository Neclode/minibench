import calendar
from datetime import date


def next_monthly_renewal(start):
    """Return the same day next month, clamping end-of-month renewals."""
    month = start.month + 1
    year = start.year
    if month == 13:
        month = 1
        year += 1

    last_day_this_month = calendar.monthrange(start.year, start.month)[1]
    day = min(start.day, last_day_this_month)
    return date(year, month, day)

