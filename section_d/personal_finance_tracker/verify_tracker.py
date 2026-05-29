# verify_tracker.py
# Automated unit testing suite for finance_tracker.py.
# Validates data serialization models, math calculations, budget alerts, and file I/O persistence.

import os
import sys
from finance_tracker import FinanceTracker, Transaction

def run_tracker_tests():
    print("=================================================")
    print("   RUNNING FINANCE TRACKER AUTOMATED TESTS       ")
    print("=================================================")
    
    test_db = 'test_finance_ledger.json'
    
    # Ensure test environment is clean
    if os.path.exists(test_db):
        os.remove(test_db)
        
    try:
        # Initialize the controller with our distinct test database
        tracker = FinanceTracker(db_filepath=test_db)
        
        # Test 1: Verification of Transaction Entity instantiations
        print("[1] Verifying Transaction object mapping and month string parsing...")
        t1 = Transaction("2026-05-15", "Food", 50.0, "Weekly groceries", "Expense")
        assert t1.get_month_str() == "2026-05", f"Wrong month parsed: {t1.get_month_str()}"
        assert t1.amount == 50.0
        assert t1.type == "Expense"
        print("  [OK] Transaction serialization maps correct properties.")
        
        # Test 2: Ingestion & JSON Persistence
        print("\n[2] Verifying record ingestion and JSON file persistence updates...")
        success, msg = tracker.add_transaction("2026-05-01", "Salary", 3000.00, "Paycheck", "Income")
        assert success is True
        
        success, msg = tracker.add_transaction("2026-05-02", "Food", 120.00, "Supermarket", "Expense")
        assert success is True
        assert "recorded successfully" in msg
        
        # Assert database file exists
        assert os.path.exists(test_db), "Database file test_finance_ledger.json was not created on disk!"
        print("  [OK] Transaction added and synced to file persistent storage.")
        
        # Test 3: Standard Statistics Math and Balances
        print("\n[3] Verifying monthly balance sheet analytics calculations...")
        summary = tracker.get_monthly_summary("2026-05")
        assert summary['total_income'] == 3000.00, f"Expected 3000.00, got {summary['total_income']}"
        assert summary['total_expense'] == 120.00, f"Expected 120.00, got {summary['total_expense']}"
        assert summary['net_savings'] == 2880.00, f"Expected 2880.00, got {summary['net_savings']}"
        assert summary['category_spend']["Food"] == 120.00, f"Expected Food spend 120.00, got {summary['category_spend']['Food']}"
        print("  [OK] Balanced sheets aggregate correctly.")
        
        # Test 4: Setting Categories Budget Caps
        print("\n[4] Verifying category budget cap allocations...")
        tracker.set_category_budget("Food", 200.00)
        assert tracker.budgets["Food"] == 200.00
        print("  [OK] Budget cap allocated correctly.")
        
        # Test 5: Under Budget Transactions
        print("\n[5] Verifying under-budget transaction entries...")
        # Current spend: 120. Adding 50. Total: 170. (Budget cap: 200) -> Should NOT trigger budget breach alert
        success, msg = tracker.add_transaction("2026-05-05", "Food", 50.00, "Dinner out", "Expense")
        assert success is True
        assert "recorded successfully" in msg
        assert "ALERT" not in msg
        print("  [OK] Under-budget expense added safely without triggering alerts.")
        
        # Test 6: Over Budget Breach Alerts Triggering
        print("\n[6] Verifying over-budget transaction alerts triggering...")
        # Current spend: 170. Adding 40. Total: 210. (Budget cap: 200) -> Should trigger budget breach alert
        success, msg = tracker.add_transaction("2026-05-10", "Food", 40.00, "Snacks", "Expense")
        assert success is True
        assert "[BUDGET EXCEEDED ALERT]" in msg, f"Budget alert hook failed to trigger! Msg: {msg}"
        print("  [OK] Budget breach alert triggered successfully at runtime.")
        
        # Test 7: Monthly Summary PDF/Text Reports Exporters
        print("\n[7] Verifying structured text audit statement exports...")
        export_success, filename = tracker.export_monthly_report("2026-05")
        assert export_success is True, f"Failed to export report file: {filename}"
        assert os.path.exists(filename), f"Report file '{filename}' was not created!"
        
        # Verify file contents are non-empty
        with open(filename, 'r') as f:
            content = f.read()
            assert "MONTHLY FINANCIAL STATEMENT" in content
            assert "Salary" in content
            assert "Food" in content
            assert "BREACHED" in content  # Verification of budget breach printed in report
            
        # Clean up exported report file
        os.remove(filename)
        print("  [OK] Structured monthly audit reports generated and written successfully.")
        
        # Test 8: Transaction Record Deletions and Persistence updates
        print("\n[8] Verifying transaction record deletions...")
        original_count = len(tracker.transactions)
        delete_success = tracker.delete_transaction(1) # delete second transaction
        assert delete_success is True
        assert len(tracker.transactions) == original_count - 1
        
        # Reload database using a new instance to verify state synchronization
        reloaded_tracker = FinanceTracker(db_filepath=test_db)
        assert len(reloaded_tracker.transactions) == original_count - 1
        print("  [OK] Transaction deletion and persistence syncing validated.")
        
        print("\n=================================================")
        print("     ALL FINANCE UNIT TESTS PASSED SUCCESSFULLY! ")
        print("=================================================")

    finally:
        # Cleanup test environment
        if os.path.exists(test_db):
            os.remove(test_db)

if __name__ == '__main__':
    run_tracker_tests()
