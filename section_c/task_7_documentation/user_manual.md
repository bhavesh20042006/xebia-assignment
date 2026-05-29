# System Operations User Manual

This manual provides instructions for setting up, running, and managing the various software tools implemented in this project.

---

## 1. System Requirements & Environment Setup

All modules in this project are designed to be extremely lightweight and run out-of-the-box without requiring any third-party external dependencies (zero-dependency design).

### Prerequisites
- **Python Interpreter:** Python 3.8 or higher is required.
- **Operating System:** Cross-platform compatibility (tested on Windows, macOS, and Linux).
- **Console Compatibility:** A modern terminal that supports standard ANSI colors is recommended.

### Installation
Clone or copy the project folders to your directory. Open a terminal and navigate to the project root:
```powershell
cd "c:\Users\BHAVESH KHULLAR\OneDrive\Desktop\xebia assignment"
```

---

## 2. Operating the Student Result Management System

The Student Result Management System is an interactive CLI database application. It manages student academic records across three major subjects (Mathematics, Science, English) and auto-saves records to a local JSON file.

### Starting the Application
Navigate to the Task 1 directory and run the script:
```powershell
cd "section_a/task_1_problem_solving"
python student_result_system_improved.py
```

### Navigating the Interactive Menu
Upon launching, a terminal dashboard will display 7 options. To select an option, type the corresponding number (1-7) and press **Enter**:

```
=================================================
   STUDENT RESULT MANAGEMENT SYSTEM (PRO V2.0)   
=================================================
  1. Add Student Record
  2. View Active Registry (Table)
  3. Search Record by Roll Number
  4. View Topper Details
  5. Class Performance Analytics (Dashboard & Graph)
  6. Delete Student Record
  7. Exit System
-------------------------------------------------
Choose action (1-7): 
```

#### Operation 1: Adding a New Student Record
1. Type `1` and press **Enter**.
2. Enter a unique **Roll Number** (alphanumeric, no spaces). Duplicate roll numbers are blocked.
3. Enter the **Student's Full Name**.
4. Enter the numerical marks obtained for **Mathematics**, **Science**, and **English** individually.
   - Marks must be valid positive integers or decimals in the range `[0.0, 100.0]`. 
   - The validation engine automatically prompts you to retry if you enter characters, negative bounds, or blank fields.
5. Upon successful entry, the system displays a formatted **Student Report Card** indicating percentages and letter grades, and auto-saves the entry to the disk.

#### Operation 2: Viewing the Active Registry Table
- Type `2` and press **Enter**.
- The system renders a clean ASCII table sorting all active students by their roll numbers. It displays their subject scores, aggregate percentage, and overall letter grade.

#### Operation 3: Searching a Student Record
- Type `3` and press **Enter**.
- Type the roll number you wish to query. 
- If found, the application prints a styled **Student Summary Card**. If not, it provides a friendly error message.

#### Operation 4: Viewing Topper Details
- Type `4` and press **Enter**.
- The system evaluates all database entries and prints the student record(s) with the highest percentage score. If there is a tie, it displays all tying toppers.

#### Operation 5: Viewing Class Performance Analytics
- Type `5` and press **Enter**.
- The system renders a **Statistical Analytics Dashboard**:
  - Class size, overall mean percentage, class median, and standard deviation ($\sigma$).
  - Total count of passing and failing students (Pass standard: Percentage $\ge 50.0\%$).
  - Overall pass rate percentage.
  - A proportional **ASCII Grade Distribution Histogram** using block graphics (`█`) representing the count of A+, A, B, C, D, and F grades in the class.

#### Operation 6: Deleting a Record
1. Type `6` and press **Enter**.
2. Type the roll number of the student you wish to remove.
3. The system prints a confirmation prompt: `Are you sure you want to permanently delete Alice Smith (Roll: S101)? (y/N)`.
4. Type `y` to confirm deletion, which updates both active memory and the persistent storage file.

#### Operation 7: Exiting the Application
- Type `7` to exit. The application prints a shutdown message and closes safely. Alternatively, you can close using `Ctrl+C` which is handled gracefully by the shutdown hook.

---

## 3. Persistent Database Storage File

Data is saved as a structured JSON file in the Task 1 directory:
- **Default Filename:** `student_records.json`
- **Location:** `section_a/task_1_problem_solving/student_records.json`
- **Backup & Editing:** You can safely backup this file. We advise against editing this file manually in a text editor to prevent syntax corruption that could block the application from loading.

---

## 4. Running the Code Verification Test Suites

We have built automated unit testing scripts to verify database mechanics, computational benchmarks, and algorithm search/sort operations.

### A. Student Result System Verification
Runs programmatic checks on model operations, duplicate validations, persistence writes, statistics math, and record deletions.
- **Run Command:**
  ```powershell
  cd "section_a/task_1_problem_solving"
  python verify_result_system.py
  ```

### B. Core Algorithms Verification
Verifies search index boundaries, sorting correctness, and shortest path node lists in the `algorithms.py` module.
- **Run Command:**
  ```powershell
  cd "section_a/task_2_algorithms"
  python algorithms.py
  ```

### C. Performance Optimization Benchmarks
Executes both brute-force ($O(N \times M)$) and optimized ($O(N+M)$) array intersection algorithms on lists containing **20,000 items** and prints execution times in milliseconds.
- **Run Command:**
  ```powershell
  cd "section_b/task_5_optimization"
  python array_intersection_optimized.py
  ```
