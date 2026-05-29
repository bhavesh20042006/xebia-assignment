# Prompt Engineering Quality Standards Handbook

This developer handbook outlines the core principles, structural patterns, and standard prompt templates required to generate clean, secure, and production-grade code using AI coding assistants.

---

## 1. The Core Prompt Engineering Framework (The RTCC Model)

A high-quality programming prompt must consist of four core elements. Haphazardly written queries produce basic, volatile code; structured inputs produce production-ready systems.

```
┌────────────────────────────────────────────────────────┐
│                        ROLE (R)                        │
│          "Act as a Senior Backend Developer..."        │
├────────────────────────────────────────────────────────┤
│                        TASK (T)                        │
│          "Implement an O(N log N) sorting system..."   │
├────────────────────────────────────────────────────────┤
│                       CONTEXT (C)                      │
│          "This runs in a memory-constrained sandbox..."│
├────────────────────────────────────────────────────────┤
│                     CONSTRAINTS (C)                    │
│          "Adhere to PEP 8; prohibit external imports..."│
└────────────────────────────────────────────────────────┘
```

1. **Role (R):** Establish the AI's professional persona (e.g. *"Act as a Senior Python Architect"* or *"Act as a Lead Penetration Tester"*). This focuses the model's training pathways on high-quality code patterns and standard conventions.
2. **Task (T):** A clear, actionable description of what must be built (e.g. *"Implement Dijkstra's shortest path algorithm using an adjacency list and min-heap"*).
3. **Context (C):** The operational environment where the code will execute (e.g. *"This module runs in a zero-dependency environment on a legacy Windows shell"*).
4. **Constraints (C):** Explicit coding standards, performance limits, and security rules (e.g. *"Adhere strictly to PEP 8 spacing, use type hints, prevent directory traversal attacks, and do not use external imports"*).

---

## 2. Advanced Prompt Engineering Patterns

### A. Few-Shot Prompting (Learning by Example)
Provide the AI with one or two examples of input-to-output mappings before presenting the final task. This is highly effective for dictating specific coding styles, formatting structures, or output formats (such as custom JSON database schemas).

### B. Bounding Constraints Pattern (Boundary Safeguarding)
Explicitly list what the AI **must not** do. Models are highly creative and prone to introducing unwanted dependencies or simplifications unless constrained.
- *Example:* `"Do not use any external packages. Prohibit the use of recursion to avoid stack overflow hazards. Do not write dummy placeholders."`

### C. The Iterative refinement Loop
If the generated code contains bugs or misses requirements, do not start a new chat. Reference the specific line numbers or error messages and ask the model to rewrite only that portion, preserving the established context.

---

## 3. Standard Technical Prompt Templates

Developers can copy and customize these templates to ensure high-quality outputs:

### Template 1: Clean Code Generation
> **Role:** Act as a Senior Python Software Engineer.
> **Task:** Write a clean, PEP 8 compliant, type-hinted module for `[Insert Goal]`.
> **Context:** The code must run in an environment with zero external dependencies.
> **Constraints:**
> - Enforce strict input validation loops for all parameters (raise custom ValueErrors for empty strings or out-of-range bounds).
> - Use highly descriptive variable names (avoid generic names like 'x', 'temp', or shadowing built-in functions).
> - Include comprehensive Google-style docstrings and inline comments explaining non-obvious logic.
> - Provide a built-in testing block utilizing assertions to verify the code's correctness at runtime.

### Template 2: Performance Optimization
> **Role:** Act as a Senior Performance Engineer.
> **Task:** Profile and optimize the provided code: `[Insert Code Block]`.
> **Context:** This code is a performance bottleneck in our database processing pipeline.
> **Constraints:**
> - Identify the Big-O Time and Space complexity of the current implementation.
> - Rewrite the algorithm to achieve optimal `[e.g. O(N)]` time complexity using appropriate data structures (such as hash maps or sets).
> - Explain the time-space trade-offs of the optimized solution compared to the baseline.
> - Include an execution time benchmarking snippet in the main block using `time.perf_counter()`.

### Template 3: Production-Level Documentation
> **Role:** Act as a Lead Technical Writer.
> **Task:** Write comprehensive Markdown API documentation for the provided class: `[Insert Class Code]`.
> **Constraints:**
> - Follow the Google Python Style Guide for docstrings exactly.
> - Detail every initialization parameter, return type, and potential exception raised.
> - Highlight security warnings (e.g. credentials management, input boundary limits).
> - Include a clean, copy-pasteable markdown usage example showing standard operational scenarios.
