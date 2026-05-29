# Mini Project Development Log: Personal Finance Tracker

This development log tracks the lifecycle, engineering iterations, debugging phases, and manual optimization decisions made during the building of the **Personal Finance Tracker** project.

---

## Phase 1: Architectural Design & Initial Generation

### A. Initial Architecture
We prompted ChatGPT/Gemini to formulate a modular layout. The generated baseline recommended:
- Mappings of transactions using list entities.
- An in-memory ledger list container.
- Basic summaries (aggregating total expenditures).
* **Deficit in Initial AI Architecture:** 
  The AI's initial architecture stored transaction logs in memory only. It did not provide budget limits checking across *specific calendar months*, nor did it parse calendar validity, which is critical for a ledger application.

---

## Phase 2: AI-Assisted Debugging Iterations

During the integration and compilation of the tracker elements, multiple logical bugs and exceptions were addressed:

### Debug 1: Handling Missing/Corrupted Database Files
* **Issue:** During the load phase, if `finance_ledger.json` was missing or contained corrupted data (empty file), the system crashed with a `json.decoder.JSONDecodeError` runtime exception.
* **AI Debug Solution:** Suggested wrapped exception handlers on file open:
  ```python
  except Exception as e:
      self.transactions = []
      self.budgets = {}
  ```
  This ensures that if the database file is corrupted or missing, the application defaults to a safe empty registry state instead of crashing.

### Debug 2: Variable Namespace Collisions on Built-in Functions
* **Issue:** The initial generated code named the transaction type parameter `type`. In Python, `type` is a built-in function used for class checking. Overriding it led to linter warnings and potential runtime collisions.
* **AI Debug Solution:** Suggested renaming the parameter to `t_type` to protect the Python built-in namespace.

---

## Phase 3: Manual Engineering Enhancements

The baseline AI-generated system was basic and had multiple limitations. We engineered five advanced, manual improvements to make the application production-grade:

### Added Feature 1: Strict Calendar Date Validation Engine
- **Why it was added:** The initial AI code accepted any text string (e.g. "yesterday" or "2026-02-30") as a date, causing errors during chronological sorting and report exports.
- **Manual Improvement:** Integrated regular expressions to enforce a strict `YYYY-MM-DD` pattern and used Python's `datetime.strptime` to verify calendar validity. Typing an impossible date (e.g. February 30th) triggers an immediate validation loop error, prompting the user for a correct entry.

### Added Feature 2: Real-time Monthly Budget Cap and Warning Alerts
- **Why it was added:** Financial tracking is passive without real-time alerts warning users of overspending.
- **Manual Improvement:** Added category-wise monthly budget ceilings. Every time a new expense is logged, the engine calculates the sum of all expenses in that specific category *within the transaction's month* (plus the new transaction's amount). If this sum exceeds the budget cap, it triggers a real-time terminal warning alert (`[BUDGET EXCEEDED ALERT]`) with a detailed breakdown of the breach.

### Added Feature 3: Dynamic ASCII Spending Graph
- **Why it was added:** Flat tabular data is hard to scan visually for distribution patterns.
- **Manual Improvement:** Developed a text-based horizontal bar chart renderer using block characters (`█`). It calculates the relative percentage contribution of each active category to the total monthly expenditure and scales the bars proportionally, adding color-coded budget status indicators (`[Under Budget]` or `[Over Budget]`) dynamically.

### Added Feature 4: Structured Monthly Audit Statement Exporter
- **Why it was added:** Users need to share, print, or archive their monthly financial statement ledgers.
- **Manual Improvement:** Programmed a report exporter that builds a beautifully formatted, audited financial statement as a text file (`monthly_report_<YYYY-MM>.txt`). The report details total income, expenses, net savings, budget statuses, and a chronological ledger of all transactions in that month.
