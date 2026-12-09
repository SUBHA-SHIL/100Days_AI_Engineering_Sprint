from typing import TypedDict


class Transaction(TypedDict):
    id: int
    category: str
    amount: float


transactions: list[Transaction] = [
    {"id": 1, "category": "Food", "amount": 500.0},
    {"id": 2, "category": "Travel", "amount": 1200.0},
    {"id": 3, "category": "Food", "amount": 300.0},
    {"id": 4, "category": "Shopping", "amount": 2000.0}
]


def calculate_total(transactions: list[Transaction]) -> float:
    return sum(transaction["amount"] for transaction in transactions)


def filter_by_category(
    transactions: list[Transaction],
    category: str
) -> list[Transaction]:

    return [
        transaction
        for transaction in transactions
        if transaction["category"] == category
    ]


def find_transaction(
    transactions: list[Transaction],
    transaction_id: int
) -> Transaction | None:

    for transaction in transactions:
        if transaction["id"] == transaction_id:
            return transaction

    return None


print("Total:", calculate_total(transactions))
print("Food:", filter_by_category(transactions, "Food"))
print("Transaction:", find_transaction(transactions, 3))