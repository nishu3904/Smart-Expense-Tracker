"""
data_handler.py
===============
Modular data handler for the Smart Expense Tracker.
Manages CRUD operations with persistent JSON storage.
"""

import json
import os
import uuid
from datetime import datetime
from typing import Optional


DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


def _load_data() -> dict:
    """Load expenses data from JSON file. Returns default structure if missing."""
    if not os.path.exists(DATA_FILE):
        return {"expenses": [], "budget": 0.0}
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
        # Ensure required keys exist
        data.setdefault("expenses", [])
        data.setdefault("budget", 0.0)
        return data
    except (json.JSONDecodeError, IOError):
        return {"expenses": [], "budget": 0.0}


def _save_data(data: dict) -> None:
    """Persist data to the JSON file."""
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# ---------------------------------------------------------------------------
# CREATE
# ---------------------------------------------------------------------------

def add_expense(
    amount: float,
    category: str,
    description: str,
    date: Optional[str] = None,
) -> dict:
    """
    Add a new expense entry.

    Args:
        amount: Expense amount (positive float).
        category: Spending category (e.g. Food, Transport).
        description: Short note about the expense.
        date: ISO-format date string (defaults to today).

    Returns:
        The newly created expense record.
    """
    data = _load_data()
    expense = {
        "id": str(uuid.uuid4()),
        "amount": round(float(amount), 2),
        "category": category.strip(),
        "description": description.strip(),
        "date": date or datetime.now().strftime("%Y-%m-%d"),
        "created_at": datetime.now().isoformat(),
    }
    data["expenses"].append(expense)
    _save_data(data)
    return expense


# ---------------------------------------------------------------------------
# READ
# ---------------------------------------------------------------------------

def get_all_expenses() -> list[dict]:
    """Return all expense records, sorted by date descending."""
    data = _load_data()
    return sorted(data["expenses"], key=lambda x: x["date"], reverse=True)


def get_expenses_by_month(year: int, month: int) -> list[dict]:
    """Return expenses filtered by a specific year and month."""
    all_expenses = get_all_expenses()
    return [
        e for e in all_expenses
        if e["date"][:7] == f"{year:04d}-{month:02d}"
    ]


def get_category_totals(expenses: list[dict]) -> dict[str, float]:
    """Aggregate expenses by category and return {category: total}."""
    totals: dict[str, float] = {}
    for exp in expenses:
        cat = exp["category"]
        totals[cat] = totals.get(cat, 0.0) + exp["amount"]
    return dict(sorted(totals.items(), key=lambda x: x[1], reverse=True))


def get_total_spending(expenses: list[dict]) -> float:
    """Return the sum of all expense amounts."""
    return round(sum(e["amount"] for e in expenses), 2)


# ---------------------------------------------------------------------------
# UPDATE
# ---------------------------------------------------------------------------

def update_expense(
    expense_id: str,
    amount: Optional[float] = None,
    category: Optional[str] = None,
    description: Optional[str] = None,
    date: Optional[str] = None,
) -> Optional[dict]:
    """
    Update fields of an existing expense by ID.

    Returns:
        The updated expense record, or None if not found.
    """
    data = _load_data()
    for expense in data["expenses"]:
        if expense["id"] == expense_id:
            if amount is not None:
                expense["amount"] = round(float(amount), 2)
            if category is not None:
                expense["category"] = category.strip()
            if description is not None:
                expense["description"] = description.strip()
            if date is not None:
                expense["date"] = date
            expense["updated_at"] = datetime.now().isoformat()
            _save_data(data)
            return expense
    return None


# ---------------------------------------------------------------------------
# DELETE
# ---------------------------------------------------------------------------

def delete_expense(expense_id: str) -> bool:
    """
    Delete an expense by its unique ID.

    Returns:
        True if deleted, False if not found.
    """
    data = _load_data()
    original_count = len(data["expenses"])
    data["expenses"] = [e for e in data["expenses"] if e["id"] != expense_id]
    if len(data["expenses"]) < original_count:
        _save_data(data)
        return True
    return False


# ---------------------------------------------------------------------------
# BUDGET
# ---------------------------------------------------------------------------

def get_budget() -> float:
    """Return the stored monthly budget."""
    data = _load_data()
    return data.get("budget", 0.0)


def set_budget(budget: float) -> float:
    """Set the monthly budget and persist it."""
    data = _load_data()
    data["budget"] = round(float(budget), 2)
    _save_data(data)
    return data["budget"]
