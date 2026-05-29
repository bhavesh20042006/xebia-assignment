# Personal Finance Ledger Engine: System Operations User Guide

This user guide describes how to set up, operate, configure, and verify the **Personal Finance Ledger Engine (Pro v1.0)**.

---

## 1. Environment & Setup

The application is engineered to run out-of-the-box on standard Python configurations with zero external dependencies.

### Prerequisites
- **Python 3.8+** installed.
- Access to a standard system terminal or shell environment.

### Startup
Open a shell, change directory to the tracker directory, and execute the controller script:
```powershell
cd "section_d/personal_finance_tracker"
python finance_tracker.py
```

---

## 2. Operating Procedures & Feature Guides

The CLI menu provides 8 operations. Select an operation by entering its index (1-8) and pressing **Enter**:

```
=================================================
    PERSONAL FINANCE LEDGER ENGINE (PRO V1.0)    
=================================================
  1. Record New Transaction
  2. View Transaction Ledger (Table)
  3. Set Monthly Category Budget Cap
  4. View Monthly Budget Allocations
  5. Monthly Performance Analytics & ASCII Graph
  6. Export Monthly Audit Report (.txt File)
  7. Delete Transaction Record
  8. Exit ledger engine
-------------------------------------------------
Choose action (1-8): 
```

### Feature 1: Recording a New Transaction
1. Select Option `1`.
2. Enter `1` for **Income** or `2` for **Expense**.
3. Enter the transaction date in standard `YYYY-MM-DD` calendar format.
   - The validation engine rejects invalid formats and physically impossible dates (e.g. `2026-06-31` or character strings) with descriptive retries.
4. Select the category index (1-7) from the predefined list (Food, Transport, Rent, Utilities, Salary, Entertainment, Miscellaneous).
5. Enter the monetary amount (positive float).
6. Enter a brief description or note.
7. Press **Enter**. If adding an expense breaches a category's budget cap, a real-time **[BUDGET EXCEEDED ALERT]** is triggered on the screen.

### Feature 2: Viewing the Transaction Table
- Select Option `2`.
- The system prints a formatted ledger table sorted chronologically by date. It lists transactions with positive green markers for incomes and negative red markers for expenses.

### Feature 3: Configuring Category Budget Caps
1. Select Option `3`.
2. Choose the target category index.
3. Enter the monthly budget ceiling cap (positive float).
4. The system updates the rules, immediately enforcing this threshold on subsequent expense records.

### Feature 4: Viewing Current Budget Configurations
- Select Option `4` to list all active monthly category budget ceilings currently active in the ledger ruleset.

### Feature 5: Monthly Performance Analytics & ASCII Graph
1. Select Option `5`.
2. Choose from the active months list.
3. The system prints a **Monthly Performance Dashboard**:
   - Total Income, Total Expenses, and Net Savings position (surplus/deficit).
   - Renders a proportional **ASCII Expense Distribution Chart** using block indicators (`█`) representing the percentage allocations.
   - Integrates status markers (`[Under Budget]` or `[Over Budget]`) on the graph next to each active category.

### Feature 6: Exporting Monthly Audit Reports
1. Select Option `6`.
2. Select the target month index.
3. The system compiles a structured audit statement, complete with financial totals, budget summaries, and chronological transaction listings, saving it as `monthly_report_<YYYY-MM>.txt` in the active directory.

### Feature 7: Deleting a Transaction
1. Select Option `7` to display the active ledger index list.
2. Enter the index ID number of the transaction you wish to delete.
3. The record is permanently removed from the ledger database and active memory.

### Feature 8: Safely Closing the Engine
- Select Option `8` to serialize and close the database engine. Alternatively, use `Ctrl+C` which is handled gracefully by the shutdown hook.

---

## 3. Persistent Database Storage

The active ledger states are saved as a structured JSON database in the active directory:
- **File:** `finance_ledger.json`
- **Data Integrity:** The database engine automatically updates the file after every insertion, configuration change, or deletion. It handles missing files by automatically generating a new empty ledger file on initialization.

---

## 4. Running the Automated Testing Suite

We have built a unit testing framework to programmatically assert the correctness of operations (insertions, budget alerts, analytics math, report exports, and file persistence).
- **Run Command:**
  ```powershell
  python verify_tracker.py
  ```
- **Test Outcomes:** Validates correct math balances, mock boundary date parsing, and file writes, outputting exit code 0 upon completion.
