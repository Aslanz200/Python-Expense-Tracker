import re

MAX_DIGITS = 15
INVALID_MESSAGE = "Enter positive whole numbers."
LIMIT_MESSAGE = "Amount must not exceed 15 digits."


def validate_amount(value):
    if not isinstance(value, str):
        raise ValueError(INVALID_MESSAGE)

    if not re.fullmatch(r"[0-9]+", value):
        raise ValueError(INVALID_MESSAGE)

    if len(value) > MAX_DIGITS:
        raise ValueError(LIMIT_MESSAGE)

    amount = int(value)

    if amount <= 0:
        raise ValueError(INVALID_MESSAGE)

    return amount


def check_budget(budget_text, expense_text):
    budget = validate_amount(budget_text)
    expense = validate_amount(expense_text)

    remaining = budget - expense

    return {
        "approved": remaining >= 0,
        "remaining": remaining
    }


def format_result(result):
    if result["approved"]:
        return f"Expense approved. Remaining budget: ${result['remaining']}"

    return f"Budget exceeded. Deficit: ${abs(result['remaining'])}"
