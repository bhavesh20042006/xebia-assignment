# Personal Finance Tracker: Initial Architectural Design

This document details the initial architectural specification for the **AI-Assisted Personal Finance Tracker**. It outlines data modeling, logical entities, persistence layout, and user interface boundaries.

---

## 1. System Overview & Core Features

The Personal Finance Tracker is designed as an interactive console utility that logs income and expenditures, monitors category budgets, and renders performance summaries.

### Planned Core Features
1. **Expense and Income Ingestion:** Add transaction items specifying Date, Category, Amount, Description, and Type (Income/Expense).
2. **Category Budgeting caps:** Set a maximum limit of monthly spending for specific categories.
3. **Data Persistence:** Automatically serialize and deserialize transaction lists to a local JSON database file.
4. **Visual Statistical reports:** Print a spending summary report by category.

---

## 2. Structural Code Architecture

The application utilizes an Object-Oriented design, dividing responsibilities into distinct entities:

```
┌────────────────────────────────────────────────────────┐
│                   CLI Interface Loop                   │
└──────────────────────────┬─────────────────────────────┘
                           │ Interacts with
                           ▼
┌────────────────────────────────────────────────────────┐
│                     FinanceTracker                     │
│  (Database repository, persistence engine & math logic)│
└──────────────────────────┬─────────────────────────────┘
                           │ Manages list of
                           ▼
┌────────────────────────────────────────────────────────┐
│                      Transaction                       │
│    (Data Entity representing single ledger record)     │
└────────────────────────────────────────────────────────┘
```

### A. Entity: `Transaction`
A data carrier representing a single financial event.
- **Attributes:**
  - `date` (str): Mapped in ISO standard `YYYY-MM-DD`.
  - `category` (str): e.g. "Food", "Transport", "Rent", "Utilities", "Salary", "Miscellaneous".
  - `amount` (float): Positive monetary value.
  - `description` (str): Brief description text.
  - `type` (str): Either `"Income"` or `"Expense"`.

### B. Controller: `FinanceTracker`
Manages the active transaction database state and handles calculations.
- **Attributes:**
  - `ledger_file` (str): Path to persistent storage.
  - `transactions` (List[Transaction]): List of current transactions.
  - `budgets` (Dict[str, float]): Category budget caps mapping category strings to monetary caps.
- **Core Methods:**
  - `add_transaction(date, category, amount, description, type) -> None`
  - `set_budget(category, cap) -> None`
  - `get_balance() -> float`
  - `get_category_summary() -> Dict[str, float]`
  - `save_to_json() -> None`
  - `load_from_json() -> None`

---

## 3. Database Schema Specification (JSON Database)

The database is structured as a single JSON object containing a `budgets` config dictionary and a serialized list of `transactions`:

```json
{
    "budgets": {
        "Food": 500.00,
        "Transport": 200.00,
        "Rent": 1000.00
    },
    "transactions": [
        {
            "date": "2026-05-01",
            "category": "Salary",
            "amount": 2500.00,
            "description": "Monthly paycheck",
            "type": "Income"
        },
        {
            "date": "2026-05-02",
            "category": "Food",
            "amount": 45.50,
            "description": "Weekly grocery list",
            "type": "Expense"
        }
    ]
}
```

---

## 4. UI Layout Mock (Console Interface)

The initial user interface will provide a simple text menu to trigger additions, view tables, and print basic reports.
- **Menu Items:**
  1. Add Transaction
  2. Set Category Budget
  3. View Transaction Ledger
  4. Category Spend Report
  5. Exit
