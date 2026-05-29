# finance_tracker.py
# Advanced AI-assisted Personal Finance Tracker.
# Manually improved with strict validations, persistent JSON storage, budget caps, real-time alert modules, ASCII bar charts, and monthly report exporters.

import json
import os
import re
import sys
from datetime import datetime
from typing import List, Dict, Tuple, Optional, Any

# ANSI Styles for beautiful CLI layout
COLOR_RESET = "\033[0m"
COLOR_HEADER = "\033[95m"
COLOR_BLUE = "\033[94m"
COLOR_GREEN = "\033[92m"
COLOR_YELLOW = "\033[93m"
COLOR_RED = "\033[91m"
COLOR_CYAN = "\033[96m"
COLOR_BOLD = "\033[1m"
COLOR_UNDERLINE = "\033[4m"

# Strip ANSI codes if terminal is not compatible or stdout is piped
if not sys.stdout.isatty():
    COLOR_RESET = COLOR_HEADER = COLOR_BLUE = COLOR_GREEN = COLOR_YELLOW = COLOR_RED = COLOR_CYAN = COLOR_BOLD = COLOR_UNDERLINE = ""


class Transaction:
    """Represents a single financial ledger record."""
    
    def __init__(self, date: str, category: str, amount: float, description: str, t_type: str):
        self.date = date  # Format YYYY-MM-DD
        self.category = category
        self.amount = amount
        self.description = description
        self.type = t_type  # "Income" or "Expense"

    def get_month_str(self) -> str:
        """Extracts the YYYY-MM string representation of the transaction's date."""
        return self.date[:7]  # Extracts YYYY-MM

    def to_dict(self) -> Dict[str, Any]:
        """Serializes the transaction structure for persistent storage."""
        return {
            'date': self.date,
            'category': self.category,
            'amount': round(self.amount, 2),
            'description': self.description,
            'type': self.type
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Transaction':
        """Instantiates a transaction record from a serialized dictionary."""
        return cls(data['date'], data['category'], data['amount'], data['description'], data['type'])


class FinanceTracker:
    """Manages transaction database files, budget parameters, and financial analysis calculations."""
    
    CATEGORIES = ["Food", "Transport", "Rent", "Utilities", "Salary", "Entertainment", "Miscellaneous"]
    
    def __init__(self, db_filepath: str = 'finance_ledger.json'):
        self.db_filepath = db_filepath
        self.transactions: List[Transaction] = []
        self.budgets: Dict[str, float] = {}  # Format: {category: monthly_cap}
        self.load_database()

    def load_database(self) -> None:
        """Loads data from the JSON file-backed database."""
        if not os.path.exists(self.db_filepath):
            self.transactions = []
            self.budgets = {}
            return
            
        try:
            with open(self.db_filepath, 'r') as file:
                data = json.load(file)
                
                # Load budgets
                self.budgets = data.get('budgets', {})
                
                # Load transactions
                self.transactions = []
                for t_data in data.get('transactions', []):
                    self.transactions.append(Transaction.from_dict(t_data))
        except Exception as e:
            print(f"{COLOR_RED}Error loading ledger database: {e}. Starting clean.{COLOR_RESET}")
            self.transactions = []
            self.budgets = {}

    def save_database(self) -> None:
        """Saves current transactions and budget rules to the JSON database."""
        try:
            serialized_transactions = [t.to_dict() for t in self.transactions]
            data = {
                'budgets': self.budgets,
                'transactions': serialized_transactions
            }
            with open(self.db_filepath, 'w') as file:
                json.dump(data, file, indent=4)
        except Exception as e:
            print(f"{COLOR_RED}Error saving database to file: {e}{COLOR_RESET}")

    def add_transaction(self, date: str, category: str, amount: float, description: str, t_type: str) -> Tuple[bool, str]:
        """
        Appends a transaction, validates monthly budgets in real-time, and syncs persistence.
        
        Returns:
            Tuple: (success_status, output_message). If the transaction is added but breaches a budget cap,
                   success_status is True and the message includes the warning notice.
        """
        transaction = Transaction(date, category, amount, description, t_type)
        self.transactions.append(transaction)
        self.save_database()
        
        # Real-time Budget Check
        if t_type == "Expense" and category in self.budgets:
            limit = self.budgets[category]
            month = transaction.get_month_str()
            total_spent = self.get_monthly_category_spend(month, category)
            
            if total_spent > limit:
                over_amount = total_spent - limit
                warning_msg = (
                    f"{COLOR_RED}{COLOR_BOLD}[BUDGET EXCEEDED ALERT]{COLOR_RESET}\n"
                    f"  Adding this expense has breached the monthly budget cap for {COLOR_CYAN}{category}{COLOR_RESET} in {month}!\n"
                    f"  Budget Limit: ${limit:.2f} | Total Monthly Spend: ${total_spent:.2f} ({COLOR_RED}+{over_amount:.2f} Over!{COLOR_RESET})"
                )
                return True, warning_msg
                
        return True, "Transaction recorded successfully."

    def set_category_budget(self, category: str, cap: float) -> None:
        """Sets a monthly budget cap for a specific category, immediately saving updates."""
        self.budgets[category] = cap
        self.save_database()

    def remove_category_budget(self, category: str) -> bool:
        """Removes a budget cap for a specific category."""
        if category in self.budgets:
            del self.budgets[category]
            self.save_database()
            return True
        return False

    def get_monthly_category_spend(self, month: str, category: str) -> float:
        """Calculates total expense amount for a category in a specific month."""
        return sum(
            t.amount for t in self.transactions 
            if t.type == "Expense" and t.category == category and t.get_month_str() == month
        )

    def get_monthly_summary(self, month: str) -> Dict[str, Any]:
        """Computes comprehensive totals, savings, and categories summaries for a target month."""
        total_income = 0.0
        total_expense = 0.0
        category_spend: Dict[str, float] = {cat: 0.0 for cat in self.CATEGORIES}
        
        for t in self.transactions:
            if t.get_month_str() == month:
                if t.type == "Income":
                    total_income += t.amount
                elif t.type == "Expense":
                    total_expense += t.amount
                    category_spend[t.category] = category_spend.get(t.category, 0.0) + t.amount
                    
        net_savings = total_income - total_expense
        
        return {
            'month': month,
            'total_income': total_income,
            'total_expense': total_expense,
            'net_savings': net_savings,
            'category_spend': category_spend
        }

    def delete_transaction(self, idx: int) -> bool:
        """Deletes a transaction based on index list and syncs persistence."""
        if 0 <= idx < len(self.transactions):
            self.transactions.pop(idx)
            self.save_database()
            return True
        return False

    def generate_ascii_spend_chart(self, category_spend: Dict[str, float]) -> str:
        """Generates a text-based ASCII distribution bar chart representing category spending percentages."""
        total_expense = sum(category_spend.values())
        if total_expense == 0.0:
            return "No expenses logged to visualize."
            
        chart = []
        chart.append(f"{COLOR_CYAN}--- Expense Distribution Chart ---{COLOR_RESET}")
        max_bar_width = 25
        
        # Filter categories with non-zero spending to keep chart clean
        active_spends = {cat: spend for cat, spend in category_spend.items() if spend > 0.0}
        
        for cat, spend in sorted(active_spends.items(), key=lambda x: x[1], reverse=True):
            pct = (spend / total_expense) * 100
            bar_len = int((pct / 100) * max_bar_width)
            bar = '█' * bar_len + '░' * (max_bar_width - bar_len)
            
            # Show budget alerts directly on the chart if applicable
            budget_str = ""
            if cat in self.budgets:
                limit = self.budgets[cat]
                if spend > limit:
                    budget_str = f" {COLOR_RED}[Over Budget: Cap ${limit:.1f}]{COLOR_RESET}"
                else:
                    budget_str = f" {COLOR_GREEN}[Under Budget: Cap ${limit:.1f}]{COLOR_RESET}"
                    
            chart.append(f"  {COLOR_BOLD}{cat:<15}{COLOR_RESET} | {bar} | {pct:>5.1f}% (${spend:.2f}){budget_str}")
        return "\n".join(chart)

    def export_monthly_report(self, month: str) -> Tuple[bool, str]:
        """Generates and writes a formal text report summarizing a target month's statement to a file."""
        # Find all transactions for this month
        month_transactions = [t for t in self.transactions if t.get_month_str() == month]
        if not month_transactions:
            return False, f"No transactions found for the month '{month}' to export."
            
        summary = self.get_monthly_summary(month)
        
        filename = f"monthly_report_{month}.txt"
        
        try:
            with open(filename, 'w') as file:
                file.write("=========================================================\n")
                file.write(f"           MONTHLY FINANCIAL STATEMENT: {month}         \n")
                file.write("=========================================================\n\n")
                
                file.write("--- FINANCIAL METRIC OVERVIEW ---\n")
                file.write(f"  Total Monthly Income:   ${summary['total_income']:.2f}\n")
                file.write(f"  Total Monthly Expenses: ${summary['total_expense']:.2f}\n")
                file.write(f"  Net Monthly Savings:    ${summary['net_savings']:.2f}\n")
                status = "SURPLUS" if summary['net_savings'] >= 0 else "DEFICIT"
                file.write(f"  Savings Position:       [{status}]\n\n")
                
                file.write("--- CATEGORY BUDGET SUMMARY ---\n")
                for cat in self.CATEGORIES:
                    spend = summary['category_spend'].get(cat, 0.0)
                    if cat in self.budgets:
                        limit = self.budgets[cat]
                        diff = limit - spend
                        flag = "OK" if diff >= 0 else "BREACHED"
                        file.write(f"  * {cat:<12} | Spent: ${spend:8.2f} / Cap: ${limit:8.2f} | Status: {flag} (Diff: ${diff:.2f})\n")
                    else:
                        file.write(f"  * {cat:<12} | Spent: ${spend:8.2f} / Cap: Uncapped   | Status: N/A\n")
                file.write("\n")
                
                file.write("--- CHRONOLOGICAL TRANSACTION LEDGER ---\n")
                file.write(f"  {'Date':<10} | {'Type':<7} | {'Category':<15} | {'Amount':<10} | {'Description':<20}\n")
                file.write("  " + "-" * 70 + "\n")
                for t in sorted(month_transactions, key=lambda x: x.date):
                    file.write(f"  {t.date:<10} | {t.type:<7} | {t.category:<15} | ${t.amount:<9.2f} | {t.description:<20}\n")
                    
                file.write("\n=========================================================\n")
                file.write("                END OF FINANCIAL REPORT                  \n")
                file.write("=========================================================\n")
                
            return True, filename
        except Exception as e:
            return False, f"Failed to export report: {str(e)}"


# --- Input Parsers and Continuous Validation Helpers ---

def get_validated_date(prompt: str) -> str:
    """Validates date format strictly as YYYY-MM-DD, rejecting invalid dates (e.g. Feb 30)."""
    date_regex = re.compile(r"^\d{4}-\d{2}-\d{2}$")
    while True:
        val = input(prompt).strip()
        if not date_regex.match(val):
            print(f"{COLOR_RED}Error: Date must strictly match format YYYY-MM-DD (e.g. 2026-05-15).{COLOR_RESET}")
            continue
        try:
            # Parse using datetime to verify physical calendar correctness
            datetime.strptime(val, "%Y-%m-%d")
            return val
        except ValueError:
            print(f"{COLOR_RED}Error: Invalid calendar date (e.g., February 30th does not exist).{COLOR_RESET}")

def get_validated_float(prompt: str, allow_zero: bool = False) -> float:
    """Parses and validates positive floating point values."""
    while True:
        try:
            val_str = input(prompt).strip()
            val = float(val_str)
            if val < 0:
                print(f"{COLOR_RED}Error: Monetary amount cannot be negative.{COLOR_RESET}")
                continue
            if val == 0 and not allow_zero:
                print(f"{COLOR_RED}Error: Monetary amount must be greater than zero.{COLOR_RESET}")
                continue
            return val
        except ValueError:
            print(f"{COLOR_RED}Error: Invalid numeric input format. Please enter a valid number.{COLOR_RESET}")

def get_validated_category(prompt: str, categories: List[str]) -> str:
    """Enforces selection from the predefined categories list."""
    print("  Available Categories:")
    for i, cat in enumerate(categories, 1):
        print(f"    [{i}] {cat}")
    while True:
        choice = input(prompt).strip()
        try:
            idx = int(choice)
            if 1 <= idx <= len(categories):
                return categories[idx - 1]
            print(f"{COLOR_RED}Error: Please enter a number between 1 and {len(categories)}.{COLOR_RESET}")
        except ValueError:
            # Fallback to string name match if they typed the category name
            matching = [cat for cat in categories if cat.lower() == choice.lower()]
            if matching:
                return matching[0]
            print(f"{COLOR_RED}Error: Category selection invalid. Type the name or the index number.{COLOR_RESET}")

def get_validated_type(prompt: str) -> str:
    """Enforces selection of 'Income' or 'Expense'."""
    while True:
        val = input(prompt).strip().lower()
        if val in ['1', 'income', 'i']:
            return "Income"
        elif val in ['2', 'expense', 'e']:
            return "Expense"
        print(f"{COLOR_RED}Error: Selection invalid. Enter 1 for Income or 2 for Expense.{COLOR_RESET}")


# --- Display Functions ---

def print_separator_line(char='=', length=60, color=COLOR_BLUE):
    """Prints styled CLI divider lines."""
    print(f"{color}{char * length}{COLOR_RESET}")

def display_ledger_table(tracker: FinanceTracker):
    """Renders the entire transaction database ledger sorted by date in a clean table."""
    if not tracker.transactions:
        print(f"\n{COLOR_YELLOW}No transactions registered in the ledger database.{COLOR_RESET}")
        return
        
    print(f"\n{COLOR_HEADER}{COLOR_BOLD}ACTIVE FINANCIAL TRANSACTION LEDGER{COLOR_RESET}")
    print_separator_line('=', 78, COLOR_BLUE)
    header = f"| {'ID':<3} | {'Date':<10} | {'Type':<7} | {'Category':<15} | {'Amount':<10} | {'Description':<20} |"
    print(f"{COLOR_BOLD}{header}{COLOR_RESET}")
    print_separator_line('-', 78, COLOR_BLUE)
    for i, t in enumerate(sorted(tracker.transactions, key=lambda x: x.date)):
        color = COLOR_GREEN if t.type == "Income" else COLOR_RED
        sign = "+" if t.type == "Income" else "-"
        print(f"| {i:<3} | {t.date:<10} | {color}{t.type:<7}{COLOR_RESET} | {t.category:<15} | {color}{sign}${t.amount:<9.2f}{COLOR_RESET} | {t.description:<20} |")
    print_separator_line('=', 78, COLOR_BLUE)


def display_monthly_analytics_dashboard(tracker: FinanceTracker):
    """Prompts for target month and prints calculations, balances, budgets, and the ASCII graph."""
    if not tracker.transactions:
        print(f"\n{COLOR_YELLOW}No ledger records available to analyze.{COLOR_RESET}")
        return
        
    # Extrapolate unique months currently active in the ledger
    active_months = sorted(list(set(t.get_month_str() for t in tracker.transactions)))
    print("\nActive months in ledger database:")
    for i, m in enumerate(active_months, 1):
        print(f"  [{i}] {m}")
        
    while True:
        choice = input(f"{COLOR_BOLD}Select month index (1-{len(active_months)}) to analyze: {COLOR_RESET}").strip()
        try:
            idx = int(choice)
            if 1 <= idx <= len(active_months):
                target_month = active_months[idx - 1]
                break
            print(f"{COLOR_RED}Error: Invalid index range.{COLOR_RESET}")
        except ValueError:
            if choice in active_months:
                target_month = choice
                break
            print(f"{COLOR_RED}Error: Invalid month selected.{COLOR_RESET}")
            
    summary = tracker.get_monthly_summary(target_month)
    
    print(f"\n{COLOR_HEADER}{COLOR_BOLD}FINANCIAL STATEMENT REPORT: {target_month}{COLOR_RESET}")
    print_separator_line('=', 55, COLOR_CYAN)
    print(f"  {COLOR_BOLD}Total Monthly Income:   {COLOR_RESET} {COLOR_GREEN}${summary['total_income']:.2f}{COLOR_RESET}")
    print(f"  {COLOR_BOLD}Total Monthly Expenses: {COLOR_RESET} {COLOR_RED}${summary['total_expense']:.2f}{COLOR_RESET}")
    
    saving_color = COLOR_GREEN if summary['net_savings'] >= 0 else COLOR_RED
    sign = "+" if summary['net_savings'] >= 0 else ""
    print(f"  {COLOR_BOLD}Net Savings Position:   {COLOR_RESET} {saving_color}{sign}${summary['net_savings']:.2f}{COLOR_RESET}")
    print_separator_line('-', 55, COLOR_CYAN)
    
    # Show dynamic ASCII Chart
    print(tracker.generate_ascii_spend_chart(summary['category_spend']))
    print_separator_line('=', 55, COLOR_CYAN)


def main():
    tracker = FinanceTracker()
    
    while True:
        print(f"\n{COLOR_BOLD}{COLOR_BLUE}================================================={COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_BLUE}    PERSONAL FINANCE LEDGER ENGINE (PRO V1.0)    {COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_BLUE}================================================={COLOR_RESET}")
        print(f"  {COLOR_BOLD}1.{COLOR_RESET} Record New Transaction")
        print(f"  {COLOR_BOLD}2.{COLOR_RESET} View Transaction Ledger (Table)")
        print(f"  {COLOR_BOLD}3.{COLOR_RESET} Set Monthly Category Budget Cap")
        print(f"  {COLOR_BOLD}4.{COLOR_RESET} View Monthly Budget Allocations")
        print(f"  {COLOR_BOLD}5.{COLOR_RESET} Monthly Performance Analytics & ASCII Graph")
        print(f"  {COLOR_BOLD}6.{COLOR_RESET} Export Monthly Audit Report (.txt File)")
        print(f"  {COLOR_BOLD}7.{COLOR_RESET} Delete Transaction Record")
        print(f"  {COLOR_BOLD}8.{COLOR_RESET} Exit ledger engine")
        print_separator_line('-', 49, COLOR_BLUE)
        
        choice = input(f"{COLOR_BOLD}Choose action (1-8): {COLOR_RESET}").strip()
        
        if choice == '1':
            print(f"\n{COLOR_CYAN}--- Record New Transaction ---{COLOR_RESET}")
            t_type = get_validated_type("  Select Type:\n    [1] Income\n    [2] Expense\n  Enter selection (1-2): ")
            date = get_validated_date("  Enter transaction date (YYYY-MM-DD): ")
            category = get_validated_category("  Select category number: ", FinanceTracker.CATEGORIES)
            amount = get_validated_float("  Enter transaction amount ($): ")
            description = input("  Enter brief description: ").strip()
            if not description:
                description = "Unspecified"
                
            success, msg = tracker.add_transaction(date, category, amount, description, t_type)
            if success:
                print(f"\n{COLOR_GREEN}Success: Transaction logged.{COLOR_RESET}")
                if "ALERT" in msg:
                    print(msg)  # Prints budget breach warning directly
            else:
                print(f"\n{COLOR_RED}Error: {msg}{COLOR_RESET}")
                
        elif choice == '2':
            display_ledger_table(tracker)
            
        elif choice == '3':
            print(f"\n{COLOR_CYAN}--- Configure Category Budget Cap ---{COLOR_RESET}")
            category = get_validated_category("  Select category to set budget cap for: ", FinanceTracker.CATEGORIES)
            cap = get_validated_float(f"  Enter maximum monthly spending cap ($) for '{category}': ")
            tracker.set_category_budget(category, cap)
            print(f"\n{COLOR_GREEN}Success: Set monthly cap for '{category}' at ${cap:.2f}.{COLOR_RESET}")
            
        elif choice == '4':
            print(f"\n{COLOR_HEADER}{COLOR_BOLD}MONTHLY CATEGORY BUDGET ALLOCATIONS{COLOR_RESET}")
            print_separator_line('=', 40, COLOR_BLUE)
            if not tracker.budgets:
                print(f"  {COLOR_YELLOW}No budget caps configured in system.{COLOR_RESET}")
            else:
                for cat, cap in tracker.budgets.items():
                    print(f"  * {COLOR_BOLD}{cat:<15}{COLOR_RESET} | Monthly Cap Limit: ${cap:8.2f}")
            print_separator_line('=', 40, COLOR_BLUE)
            
        elif choice == '5':
            display_monthly_analytics_dashboard(tracker)
            
        elif choice == '6':
            print(f"\n{COLOR_CYAN}--- Export Monthly Audit Report ---{COLOR_RESET}")
            if not tracker.transactions:
                print(f"{COLOR_RED}Error: Ledger contains no transaction records to export.{COLOR_RESET}")
                continue
            active_months = sorted(list(set(t.get_month_str() for t in tracker.transactions)))
            print("Available months in database:")
            for i, m in enumerate(active_months, 1):
                print(f"  [{i}] {m}")
            while True:
                choice_m = input(f"Select month index (1-{len(active_months)}): ").strip()
                try:
                    idx = int(choice_m)
                    if 1 <= idx <= len(active_months):
                        target_month = active_months[idx - 1]
                        break
                    print(f"{COLOR_RED}Error: Out of range index.{COLOR_RESET}")
                except ValueError:
                    if choice_m in active_months:
                        target_month = choice_m
                        break
                    print(f"{COLOR_RED}Error: Invalid month selection.{COLOR_RESET}")
                    
            success, result_msg = tracker.export_monthly_report(target_month)
            if success:
                print(f"\n{COLOR_GREEN}Success: Document exported as '{result_msg}' in target directory.{COLOR_RESET}")
            else:
                print(f"\n{COLOR_RED}Error: {result_msg}{COLOR_RESET}")
                
        elif choice == '7':
            display_ledger_table(tracker)
            if not tracker.transactions:
                continue
            idx_str = input(f"\n{COLOR_BOLD}Enter transaction ID to permanently delete: {COLOR_RESET}").strip()
            try:
                idx = int(idx_str)
                if tracker.delete_transaction(idx):
                    print(f"\n{COLOR_GREEN}Success: Record removed from active ledger database.{COLOR_RESET}")
                else:
                    print(f"\n{COLOR_RED}Error: ID '{idx}' is out of bounds.{COLOR_RESET}")
            except ValueError:
                print(f"\n{COLOR_RED}Error: Please enter a valid numerical ID index.{COLOR_RESET}")
                
        elif choice == '8':
            print(f"\n{COLOR_GREEN}Ledger synchronized. Closing Personal Finance database. Goodbye!{COLOR_RESET}")
            break
            
        else:
            print(f"\n{COLOR_RED}Invalid option selected. Select a number between 1 and 8.{COLOR_RESET}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{COLOR_YELLOW}Execution interrupted by user. Exiting safely...{COLOR_RESET}")
        sys.exit(0)
