# verify_result_system.py
# Automated programmatic unit verification for student_result_system_improved.py.
# Tests student models, result manager business logic, persistence, and statistics without user interaction.

import os
import sys
from student_result_system_improved import ResultManager, Student

def test_result_manager():
    print("========================================")
    print("    RUNNING STUDENT SYSTEM UNIT TESTS   ")
    print("========================================")
    
    test_db = 'test_student_records.json'
    
    # Ensure test environment is clean
    if os.path.exists(test_db):
        os.remove(test_db)
        
    try:
        # Initialize Result Manager with a distinct test database
        manager = ResultManager(db_filepath=test_db)
        
        # Test 1: Student object creation and correct grades
        print("[1] Verifying Student object instantiation and grade mapping...")
        s1_marks = {"Mathematics": 95.0, "Science": 90.0, "English": 88.0}
        # Percentage: 273 / 300 = 91.0% -> Expected Grade: 'A+'
        s1 = Student("Alice Smith", "S101", s1_marks)
        assert s1.percentage == 91.0, f"Expected 91.0%, got {s1.percentage}%"
        assert s1.grade == 'A+', f"Expected A+, got {s1.grade}"
        
        s2_marks = {"Mathematics": 45.0, "Science": 50.0, "English": 52.0}
        # Percentage: 147 / 300 = 49.0% -> Expected Grade: 'F'
        s2 = Student("Bob Jones", "S102", s2_marks)
        assert s2.percentage == 49.0, f"Expected 49.0%, got {s2.percentage}%"
        assert s2.grade == 'F', f"Expected F, got {s2.grade}"
        print("  [OK] Student objects correct.")

        # Test 2: Adding records and persistence write
        print("\n[2] Verifying record insertion and database persistence...")
        success, msg = manager.add_student("Alice Smith", "S101", s1_marks)
        assert success is True, f"Failed to add student S101: {msg}"
        
        success, msg = manager.add_student("Bob Jones", "S102", s2_marks)
        assert success is True, f"Failed to add student S102: {msg}"
        
        # Assert database file exists and was written
        assert os.path.exists(test_db), "Database file was not written to disk!"
        print("  [OK] Record insertion and database file creation validated.")

        # Test 3: Preventing Duplicate Roll Numbers
        print("\n[3] Verifying duplicate roll number handling...")
        s3_marks = {"Mathematics": 80.0, "Science": 80.0, "English": 80.0}
        success, msg = manager.add_student("Duplicate Name", "S101", s3_marks)
        assert success is False, "Allowed duplicate roll number insertion!"
        print("  [OK] Duplicate insertion blocked successfully.")

        # Test 4: Record Retrieval/Search
        print("\n[4] Verifying search by roll number...")
        retrieved = manager.search_student("S101")
        assert retrieved is not None, "Failed to retrieve existing record."
        assert retrieved.name == "Alice Smith", "Retrieved incorrect record name."
        
        missing = manager.search_student("INVALID_ID")
        assert missing is None, "Retrieved non-existent record."
        print("  [OK] Search queries validated.")

        # Test 5: Topper Identification
        print("\n[5] Verifying topper details calculation...")
        toppers = manager.get_topper()
        assert len(toppers) == 1, "Incorrect topper count."
        assert toppers[0].roll_no == "S101", f"Wrong topper identified: {toppers[0].roll_no}"
        print("  [OK] Topper calculated correctly.")

        # Test 6: Class Statistics Calculation
        print("\n[6] Verifying class statistical analytics...")
        stats = manager.get_class_statistics()
        assert stats is not None, "Failed to compute statistics."
        assert stats['count'] == 2, f"Expected 2 students, got {stats['count']}"
        assert stats['mean'] == 70.0, f"Expected mean 70.0%, got {stats['mean']}%"  # (91.0 + 49.0) / 2
        assert stats['median'] == 70.0, f"Expected median 70.0%, got {stats['median']}%"
        assert stats['passed'] == 1, f"Expected 1 passed, got {stats['passed']}"
        assert stats['failed'] == 1, f"Expected 1 failed, got {stats['failed']}"
        assert stats['pass_rate'] == 50.0, f"Expected 50.0% pass rate, got {stats['pass_rate']}%"
        print("  [OK] Statistical analytics validated.")

        # Test 7: Deletion and Database update
        print("\n[7] Verifying student deletion and persistence updates...")
        delete_success = manager.delete_student("S102")
        assert delete_success is True, "Failed to delete student."
        
        # Verify student is removed from database
        deleted_student = manager.search_student("S102")
        assert deleted_student is None, "Record was not deleted from active list."
        
        # Reload manager to ensure persistent state was synced
        new_manager = ResultManager(db_filepath=test_db)
        assert new_manager.search_student("S102") is None, "Deleted record remained in persistent storage!"
        print("  [OK] Deletion and persistent updates validated.")

        print("\n========================================")
        print("     ALL UNIT TESTS PASSED SUCCESSFULLY! ")
        print("========================================")

    finally:
        # Cleanup test environment
        if os.path.exists(test_db):
            os.remove(test_db)

if __name__ == '__main__':
    test_result_manager()
