from dataclasses import dataclass

def monthly_interest(principal: float, annual_rate: float = 12.0) -> float:
    return principal * annual_rate / 12 / 100

class InvalidAmountError(ValueError):
    pass

class InsufficientFundsError(ValueError):
    pass

@dataclass
class Transaction:
    kind: str
    amount: float

def parse_amount(text: str) -> float:
    try:
        amount = float(text.replace(",", ""))
    except ValueError:
        raise InvalidAmountError(f"not a number: {text}")
    if amount < 0:
        raise InvalidAmountError(f"amount cannot be negative: {text}")
    return amount

def apply(balance: float, t: Transaction) -> float:
    if t.kind == "deposit":
        return balance + t.amount
    if t.amount > balance:
        raise InsufficientFundsError(f"cannot withdraw {t.amount} from {balance}")
    return balance - t.amount

def process(balance: float, transactions: list[Transaction]) -> tuple[float, int]:
    refused = 0
    for t in transactions:
        try:
            balance = apply(balance, t)
        except InsufficientFundsError:
            refused += 1
    return balance, refused