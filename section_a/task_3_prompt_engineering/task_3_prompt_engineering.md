# Task 3: Prompt Engineering Challenge Catalog

This catalog outlines the transformation of standard programming prompts from basic, poor-quality queries into highly optimized, structured prompts. It demonstrates the direct impact of Prompt Engineering on the quality, safety, performance, and documentability of the resulting code.

---

## Challenge 1: Clean Code Generation (Type Hinting & Standards)

### A. The Poor Prompt
> "Write a python function to check if a number is prime."

* **Resulting Output Quality:** 
  Generates a basic function without parameter types, PEP 8 adherence, or input boundary checking (e.g., negative values).
  ```python
  def is_prime(n):
      for i in range(2, n):
          if n % i == 0:
              return False
      return True
  ```

### B. The Optimized Prompt
> "Write a clean, PEP 8 compliant, type-hinted Python function that checks if a given integer is a prime number. Use appropriate naming conventions and Google-style docstrings. Handle edge cases such as negative numbers, zero, and one. Use the optimized trial division method up to the square root of the number ($\sqrt{N}$). Provide three assert-based test cases."

### C. Output Improvement (After)
```python
import math

def is_prime(number: int) -> bool:
    """Checks if a given integer is a prime number.

    Utilizes the trial division method up to the square root of the number,
    achieving a time complexity of O(sqrt(N)).

    Args:
        number: The integer to evaluate.

    Returns:
        True if the number is prime, False otherwise.
    """
    # Negative numbers, 0, and 1 are not prime
    if number <= 1:
        return False
        
    # 2 is the only even prime number
    if number == 2:
        return True
        
    # Exclude all other even numbers
    if number % 2 == 0:
        return False

    # Check odd factors up to the square root
    limit = int(math.isqrt(number))
    for divisor in range(3, limit + 1, 2):
        if number % divisor == 0:
            return False
            
    return True

# Validation Test Cases
assert is_prime(11) is True, "11 is a prime number"
assert is_prime(4) is False, "4 is not a prime number"
assert is_prime(-7) is False, "Negative numbers cannot be prime"
print("All clean code assertions passed.")
```

---

## Challenge 2: Performance Optimization (Big-O and Data Structures)

### A. The Poor Prompt
> "Optimise my python code for finding duplicates in a list:
> duplicates = []
> for x in my_list:
>     if my_list.count(x) > 1:
>         duplicates.append(x)"

* **Resulting Output Quality:** 
  The AI might just write a basic list-comprehension which keeps the same $O(N^2)$ time complexity due to the nested `count()` scanning.

### B. The Optimized Prompt
> "Analyze the time and space complexity of the provided Python code that identifies duplicates. Explain why it is inefficient. Then, rewrite it as an optimized function. The solution must achieve O(N) time complexity and O(N) space complexity by using a hash set. It must return a list of unique duplicates and preserve the original order of insertion of the duplicate elements."

### C. Output Improvement (After)
#### Analysis of Bottlenecks
The initial code has a time complexity of **$O(N^2)$**. The loop runs $N$ times, and inside it, the `my_list.count(x)` method scans the entire list of size $N$ to count occurrences. This nested linear scan is a major performance bottleneck.

#### Optimized Python Code
```python
from typing import List, Any

def find_duplicates_optimized(items: List[Any]) -> List[Any]:
    """Finds duplicate values in a list with optimal performance.
    
    Time Complexity: O(N) - single pass over the list.
    Space Complexity: O(N) - auxiliary hash sets to store history.
    """
    seen = set()
    duplicates = set()
    ordered_duplicates = []
    
    for item in items:
        if item in seen:
            if item not in duplicates:
                duplicates.add(item)
                ordered_duplicates.append(item)
        else:
            seen.add(item)
            
    return ordered_duplicates

# Demonstration
sample_data = [4, 5, 9, 4, 1, 5, 9, 9, 2]
# Expected duplicates in order of first duplication: [4, 5, 9]
print("Duplicates found:", find_duplicates_optimized(sample_data))
```

---

## Challenge 3: Beginner-Friendly Concepts

### A. The Poor Prompt
> "What is recursion?"

* **Resulting Output Quality:** 
  Produces a highly mathematical definition featuring base cases and inductive steps, which can intimidate a student without a strong programming background.

### B. The Optimized Prompt
> "Explain the concept of 'Recursion' in programming to a beginner who has no prior computer science background. Use a vivid real-world analogy (such as Russian nesting dolls or a mirror reflection), avoid complex jargon, keep the tone encouraging, and provide a clear, step-by-step trace of a simple factorial(3) call."

### C. Output Improvement (After)
#### Understanding Recursion: The Nesting Doll Analogy
Imagine you have a large Russian nesting doll. Inside it is a slightly smaller doll, and inside that is another, even smaller doll. You want to find a tiny gold key hidden inside the very smallest doll.
Your instructions are:
1. Open the doll.
2. If there is another doll inside, repeat the process (open it!).
3. If you reach the final, smallest doll and find the key, stop.

In programming, **recursion is simply a function that calls itself** to solve a smaller version of the same problem. 
Every recursive function needs two main rules:
1. **The Base Case (The Stopping Point):** The smallest doll where you find the key and stop. Without this, you would open dolls forever and crash!
2. **The Recursive Step (The Action):** Opening the current doll and repeating the instruction on the next smaller doll.

#### Step-by-Step Visual Trace: Calculating Factorial of 3
Factorial (written as `3!`) is the product of all positive integers less than or equal to 3. (i.e., $3 \times 2 \times 1$).

Here is how the computer solves `factorial(3)` recursively:
```
[Call 1] factorial(3) -> asks: "Is it 1?" No! So return 3 * factorial(2)  (Waiting...)
  │
  └───[Call 2] factorial(2) -> asks: "Is it 1?" No! So return 2 * factorial(1)  (Waiting...)
        │
        └───[Call 3] factorial(1) -> asks: "Is it 1?" YES! (Base Case Reached). Return 1.
```
Now, the answers bubble back up to solve the waiting calculations:
```
  [Call 3] returns 1.
  [Call 2] receives 1, calculates: 2 * 1 = 2, and returns 2.
  [Call 1] receives 2, calculates: 3 * 2 = 6, and returns 6.
```
Final Answer: **6**.

---

## Challenge 4: Production-Level Documentation

### A. The Poor Prompt
> "Document this python class:
> class DBConnection:
>     def __init__(self, host, user, pwd):
>         self.host = host
>         self.user = user
>         self.pwd = pwd
>     def connect(self):
>         print('connected')"

* **Resulting Output Quality:** 
  Generates basic inline comments explaining what each variable stores, missing standard documentation formats, exceptions, and security practices.

### B. The Optimized Prompt
> "Act as a Lead Technical Writer. Write production-level API documentation for the provided database class. Adhere strictly to the Google Python Style Guide for docstrings. Explicitly document:
> 1. The class purpose and architectural role.
> 2. Initialization parameters (including types, defaults, and security warnings regarding credentials).
> 3. The `connect` method, specifying connection timeouts, return values, exceptions raised, and thread-safety details.
> 4. Include a markdown-formatted usage example."

### C. Output Improvement (After)
```python
import logging
from typing import Optional

class DBConnection:
    """Manages secure connections to the application database.

    This class encapsulates database connection parameters and provides
    methods to establish and verify socket connections to the database host.
    
    Attributes:
        host (str): The network address or hostname of the database server.
        user (str): The database username authorized for access.
        pwd (str): The cleartext password. Note: Credentials should be
            loaded from secure environment variables rather than hardcoded.
    """

    def __init__(self, host: str, user: str, pwd: str) -> None:
        """Initializes the DBConnection instance.

        Args:
            host: The IP address or hostname of the database server.
            user: Database username.
            pwd: Password associated with the username.

        Raises:
            ValueError: If host or user parameters are empty strings.
            
        Security Warning:
            Never hardcode the `pwd` parameter in source files. Pass
            credentials from safe vaults or environment variables.
        """
        if not host.strip():
            raise ValueError("Database host address cannot be empty.")
        if not user.strip():
            raise ValueError("Database user cannot be empty.")
            
        self.host = host
        self.user = user
        self.pwd = pwd
        self._connection_state = False

    def connect(self, timeout: int = 30) -> bool:
        """Establishes an active network connection to the database host.

        This method attempts to open a network socket connection to the database
        server specified during initialization. It is not thread-safe.

        Args:
            timeout: The maximum connection timeout in seconds. Defaults to 30.

        Returns:
            True if the connection was established, False otherwise.

        Raises:
            ConnectionTimeoutError: If the server does not respond within the
                specified timeout period.
            PermissionError: If the credentials provided are rejected.
        """
        logging.info("Attempting connection to %s under user %s...", self.host, self.user)
        # Simulation of connection logic
        self._connection_state = True
        return self._connection_state
```

---

## Challenge 5: Exception Handling & Cybersecurity

### A. The Poor Prompt
> "Write code to read a file in python."

* **Resulting Output Quality:** 
  Generates `open('file.txt').read()`, which has no exception handling (crashes if file is missing) and has a security loophole (path traversal vulnerability if file path comes from user inputs).

### B. The Optimized Prompt
> "Write a secure, production-grade Python function to read files from a specific local directory. The function must:
> 1. Securely validate the path, preventing 'Directory Traversal Attacks' (verify that the resolved path is strictly within the designated base directory).
> 2. Catch and handle specific filesystem exceptions (FileNotFoundError, PermissionError, IsADirectoryError, UnicodeDecodeError) individually, returning structured error messages.
> 3. Ensure the file stream is closed correctly using a context manager."

### C. Output Improvement (After)
```python
import os
from pathlib import Path
from typing import Dict, Union

def secure_read_file(filename: str, base_dir: str) -> Dict[str, Union[bool, str]]:
    """Securely reads a text file's contents from within a restricted base directory.
    
    Prevents path traversal attacks (e.g. filename='../../etc/passwd') and
    gracefully handles common filesystem exceptions.
    
    Args:
        filename: Relative path of the target file to read.
        base_dir: Absolute path of the directory allowed to be accessed.
        
    Returns:
        A dictionary containing:
            - 'success' (bool): True if read was successful, False otherwise.
            - 'content' (str): File content if successful, or error details.
    """
    try:
        # Resolve absolute canonical paths (resolves symlinks and '..')
        resolved_base = Path(base_dir).resolve()
        target_path = Path(resolved_base, filename).resolve()
        
        # Security Boundary Check: Enforce base directory containment
        if not target_path.is_relative_to(resolved_base):
            return {
                "success": False,
                "content": "Security Violation: Directory traversal detected."
            }
            
        # Safe reading using context manager
        with open(target_path, 'r', encoding='utf-8') as file:
            content = file.read()
            
        return {
            "success": True,
            "content": content
        }
        
    except FileNotFoundError:
        return {"success": False, "content": "File not found."}
    except PermissionError:
        return {"success": False, "content": "Access denied. Insufficient read permissions."}
    except IsADirectoryError:
        return {"success": False, "content": "Target path is a directory, not a file."}
    except UnicodeDecodeError:
        return {"success": False, "content": "File reading failed: Invalid UTF-8 encoding."}
    except Exception as e:
        return {"success": False, "content": f"An unexpected error occurred: {str(e)}"}
```
