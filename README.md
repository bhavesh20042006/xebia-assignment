# Practical Use of AI Tools in Programming: Master Assignment Report

* **Student:** Bhavesh Khullar
* **Objective:** Learn AI-assisted coding, debugging, optimization, documentation, and computational comparisons using ChatGPT, Gemini, NotebookLM, and Antigravity.
* **Submission Repository:** [GitHub Link](https://github.com/bhavesh20042006/xebia-assignment.git)

---

## 1. Master Workspace Directory Map

This project is organized into structured section folders, containing runnable code and analytical reports. Click the links below to navigate to specific files:

```
c:/Users/BHAVESH KHULLAR/OneDrive/Desktop/xebia assignment/
│
├── GitHub_Link.txt                           # [VIEW] Submission GitHub link file
├── README.md                                 # [VIEW] Master README and Final Report (This file)
│
├── section_a/ (AI-Assisted Coding Tasks)
│   ├── task_1_problem_solving/
│   │   ├── student_result_system_initial.py  # [CODE] Baseline volatile AI-generated system
│   │   ├── student_result_system_improved.py # [CODE] Enhanced OOP JSON-persisted system
│   │   ├── verify_result_system.py           # [CODE] Programmatic result system test runner
│   │   └── task_1_analysis.md                # [REPORT] Prompt engineering & manual improvements review
│   │
│   ├── task_2_algorithms/
│   │   ├── algorithms.py                     # [CODE] Search, Sort, and Dijkstra graph implementations
│   │   └── task_2_analysis.md                # [REPORT] Complexity comparison & AI code generation review
│   │
│   └── task_3_prompt_engineering/
│       └── task_3_prompt_engineering.md      # [REPORT] 5 Poor vs. 5 Optimized prompt engineering catalog
│
├── section_b/ (AI for Debugging & Optimization)
│   ├── task_4_debugging/
│   │   ├── buggy_code.py                     # [CODE] Raw buggy Python script
│   │   ├── debugged_code.py                  # [CODE] Corrected, robust Python script
│   │   └── task_4_analysis.md                # [REPORT] Error classifications (Syntax, Runtime, Logical)
│   │
│   └── task_5_optimization/
│       ├── array_intersection_brute_force.py # [CODE] Nested loop O(N * M) baseline search
│       ├── array_intersection_optimized.py   # [CODE] Hash-set O(N + M) search with benchmark harness
│       └── task_5_analysis.md                # [REPORT] Computational complexity profiling report
│
├── section_c/ (AI for Documentation & Learning)
│   ├── task_6_notebooklm/
│   │   ├── dbms_indexing_source.md           # [REPORT] Technical source literature on DBMS Indexing
│   │   ├── notebooklm_workspace.md           # [REPORT] Grounded study guides, FAQs & conceptual analogies
│   │   └── task_6_reflection.md              # [REPORT] Simulated workspace UI and Q&A chat reflection
│   │
│   └── task_7_documentation/
│       ├── api_documentation.md              # [REPORT] API reference catalog for python modules
│       ├── user_manual.md                    # [REPORT] Systems setup and operations manual
│       └── documentation_comparison.md       # [REPORT] Human-written vs. AI-generated comparison study
│
├── section_d/ (Mini Project using AI Tools)
│   ├── personal_finance_tracker/
│   │   ├── initial_architecture.md           # [REPORT] AI-generated initial blueprint schemas
│   │   ├── finance_tracker.py                # [CODE] Advanced, persisted CLI ledger engine
│   │   ├── verify_tracker.py                 # [CODE] Programmatic finance tracker test runner
│   │   ├── user_guide.md                     # [REPORT] App configurations and feature manuals
│   │   └── development_log.md                # [REPORT] Chronological dev logs & debugging audits
│   │
│   └── comparative_analysis.md               # [REPORT] Mandatory four-AI parameter comparison matrix
│
└── section_e/ (Viva + Prompt Engineering Quality)
    ├── reflection_answers.md                 # [REPORT] In-depth answers to the 5 Final Reflection Questions
    ├── prompt_engineering_standards.md       # [REPORT] Handbook of prompting standards and templates
    └── ethical_ai_guidelines.md              # [REPORT] Principles of responsible AI coding & licensing
```

---

## 2. Project Executive Summary

### Section A: AI-Assisted Coding Tasks
- **Task 1: Student Result System:** Developed an OOP interactive CLI database. Manually optimized the baseline AI code by adding persistent JSON storage, multi-subject analytics, and a dynamic ASCII spending bar chart (`█`) in the console, supported by input validations.
- **Task 2: Algorithm Understandings:** Coded iterative and recursive Binary Search, stable Merge Sort, and priority-queue (heap) based Dijkstra shortest path. Programmed a self-testing block verifying index bounds and route weights.
- **Task 3: Prompt Engineering:** Crafted a catalog of 5 poor prompts and transformed them into 5 optimized, context-framing queries with strict boundary constraints.

### Section B: AI for Debugging & Optimization
- **Task 4: Debugging:** Diagnosed list index off-by-ones (`IndexError`), divide-by-zero crashes (`ZeroDivisionError`), and built-in name shadowing in the buggy sample. Fixed the defects in `debugged_code.py` using direct iteration and check guards.
- **Task 5: Optimization:** Remediated a quadratic-time ($O(N \times M)$) brute-force array intersection. Coded an optimized linear-time ($O(N+M)$) hash-set search, resulting in a **99.88% reduction in runtime latency** (speeding up search times from `2,782.28 ms` to `3.12 ms`, an **892.67x performance gain** on 20,000 items).

### Section C: AI for Documentation & Learning
- **Task 6: NotebookLM Activity:** Modeled a technical learning notebook on DBMS Indexing (B-Trees, B+ Trees, and page mapping). Documented simulated visual workspaces and analysed NotebookLM’s strong footnote grounding vs. conversational chat interfaces.
- **Task 7: Documentation Assistant:** Compiled type-hinted API specifications, operational setup guides, and wrote a comparative study evaluating the speed, accuracy, styling, and "context drift" differences of Human vs. AI documentation.

### Section D: Mini Project: Personal Finance Tracker
- Developed the **Personal Finance Ledger Engine (Pro v1.0)**, featuring auto-save JSON persistence, dates calendar verification, positive float locks, category monthly budget caps, real-time spending warnings (`[BUDGET EXCEEDED ALERT]`), visual terminal spending proportions charts, and structured text audit statement exporters.
- Evaluated ChatGPT, Gemini, NotebookLM, and Antigravity in the mandatory comparative matrix.

### Section E: Final Reflections & Prompt Standards
- Penned academic answers to the final reflections, outlining the advantages of agentic tool-use execution systems (Antigravity) over single-turn conversational prompts, and detailing code safety guidelines (directory traversals, injection issues, copyleft licensing contaminations).
- Structured developer prompt handbooks and ethical coding SOPs.

---

## 3. Operations & Test Runner Manual

All program modules run out-of-the-box on standard Python 3.8+ environments with **zero external dependencies**.

### A. Run Interactive Applications
* **Student Result Management System (Task 1):**
  ```powershell
  cd "section_a/task_1_problem_solving"
  python student_result_system_improved.py
  ```
* **Personal Finance Ledger Engine (Task 8):**
  ```powershell
  cd "section_d/personal_finance_tracker"
  python finance_tracker.py
  ```

### B. Run Automated Verification Test Suites
* **Student Result System Unit Tests:**
  ```powershell
  cd "section_a/task_1_problem_solving"
  python verify_result_system.py
  ```
* **Search, Sort, and Shortest-Path Algorithmic Tests:**
  ```powershell
  cd "section_a/task_2_algorithms"
  python algorithms.py
  ```
* **Array Intersection Optimization Benchmark Runner:**
  ```powershell
  cd "section_b/task_5_optimization"
  python array_intersection_optimized.py
  ```
* **Personal Finance Tracker Unit Tests:**
  ```powershell
  cd "section_d/personal_finance_tracker"
  python verify_tracker.py
  ```
