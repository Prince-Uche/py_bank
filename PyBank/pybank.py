def validate_email(email):
    if email.count('@') < 1 or len(email) < 8 or email.startswith('@') or email.endswith('@'):
        return False
    return True


def calculate_balance(transactions):
    deposit = 0
    withdrawal = 0
    for transaction in transactions:
        if transaction > 0:
            deposit += transaction
        if transaction < 0:
            withdrawal -= transaction
    if deposit - withdrawal < 0:
        raise ValueError("Deposit cannot be negative")
    if len(transactions) == 0:
        return 0
    return deposit - withdrawal


def is_strong_password(password):
    if len(password) >= 8:
        return True
    return False


def compute_compound_interest(balance, rate, years):
    if rate < 0:
        raise ValueError("Rate cannot be negative")
    if years < 1:
        raise ValueError("Years must be at least 1")
    final_balance = balance * (1 + rate) ** years
    return round(final_balance, 2)


def get_transaction_summary(transactions):
    total_credits = 0
    total_debits = 0

    for transaction_type, amount in transactions:
        if transaction_type == "credit" and amount > 0:
            total_credits += amount
        elif transaction_type == "debit" and amount > 0:
            total_debits += amount
        else:
            raise ValueError(f"Invalid transaction type: {transaction_type}")

    net_balance = total_credits - total_debits
    transaction_count = len(transactions)

    return [
        ["total_credits", total_credits],
        ["total_debits", total_debits],
        ["net_balance", net_balance],
        ["transaction_count", transaction_count]
    ]
