"""Date arithmetic on YYYY-MM-DD strings."""
from datetime import date


def shift(d, months):
    """Move a date by whole months (negative = earlier). Days after the 28th become the 28th."""
    y, m = divmod(int(d[:4]) * 12 + int(d[5:7]) - 1 + months, 12)
    return date(y, m + 1, min(int(d[8:]), 28)).isoformat()
