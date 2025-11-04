from decimal import Decimal, getcontext

def calculate_pi(n):
    """Return n digits of Pi using a slow but simple algorithm (for demo)."""
    getcontext().prec = n + 2
    pi = Decimal(0)
    k = 0
    while k < n:
        pi += (Decimal(16) ** -k) * (
            Decimal(4) / (8*k + 1)
            - Decimal(2) / (8*k + 4)
            - Decimal(1) / (8*k + 5)
            - Decimal(1) / (8*k + 6)
        )
        k += 1
    return str(pi)[:n+2]
