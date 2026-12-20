def calculate_tax(amount: float) -> float:
    return round(amount * 0.20, 2)


def format_invoice_line(item: str, amount: float) -> str:
    return f'{item}: {amount}'
