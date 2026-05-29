# Codebase API Specification Reference

This document provides the standard API specification for the classes, methods, and functions developed across **Section A** and **Section B** of this project.

---

## 1. Student Result Management System (`student_result_system_improved.py`)

### A. Class: `Student`
Encapsulates individual student data, computes subject marks, percentages, and outputs letter grades.

#### `__init__(self, name: str, roll_no: str, marks: Dict[str, float]) -> None`
* **Description:** Initializes a new `Student` instance and immediately triggers aggregate and grade calculations.
* **Parameters:**
  - `name` (str): Full name of the student. Must be non-empty.
  - `roll_no` (str): Unique alphanumeric roll identifier.
  - `marks` (Dict[str, float]): Dictionary mapping subject strings (Mathematics, Science, English) to float marks in the range `[0.0, 100.0]`.
* **Attributes Calculated Post-Initialization:**
  - `total_marks` (float): Sum of all subject marks.
  - `percentage` (float): Overall percentage calculated out of 300 maximum possible marks.
  - `grade` (str): Overall letter grade mapped from `percentage`.

#### `calculate_overall_grade(self) -> str`
* **Description:** Internal helper that evaluates `self.percentage` and maps it to a standard letter grade.
* **Returns:** String letter grade (e.g. `'A+'`, `'A'`, `'B'`, `'C'`, `'D'`, or `'F'`).

#### `to_dict(self) -> Dict[str, Any]`
* **Description:** Serializes student data into a primitive dictionary structure suitable for JSON encoding.
* **Returns:** Dictionary containing `name`, `roll_no`, `marks`, `total_marks`, `percentage`, and `grade`.

#### `from_dict(cls, data: Dict[str, Any]) -> Student`
* **Description:** Class method that instantiates a `Student` object from serialized dictionary data.
* **Parameters:**
  - `data` (Dict[str, Any]): Serialized student data record.
* **Returns:** A new instantiated `Student` object.

---

### B. Class: `ResultManager`
Maintains the student database, handles autosave persistence, and generates statistical analytics.

#### `__init__(self, db_filepath: str = 'student_records.json') -> None`
* **Description:** Initializes the repository state and loads records from disk.
* **Parameters:**
  - `db_filepath` (str): Absolute or relative path to the persistent JSON storage file. Defaults to `'student_records.json'`.

#### `load_database(self) -> None`
* **Description:** Reads, parses, and deserializes records from the JSON database file, handling file-not-found or corrupt scenarios gracefully.

#### `save_database(self) -> None`
* **Description:** Serializes the active student directory and writes it to disk.

#### `add_student(self, name: str, roll_no: str, marks: Dict[str, float]) -> Tuple[bool, str]`
* **Description:** Creates a new `Student` record, appends it to the active registry, and triggers `save_database()`.
* **Parameters:**
  - `name` (str): Student full name.
  - `roll_no` (str): Unique roll number.
  - `marks` (Dict[str, float]): Subject marks dictionary.
* **Returns:** A tuple of `(success_status, status_message)`.
  - `success_status` is `False` if the roll number already exists.

#### `search_student(self, roll_no: str) -> Optional[Student]`
* **Description:** Queries the database for a student record matching the roll number.
* **Parameters:**
  - `roll_no` (str): Target roll number.
* **Returns:** The matching `Student` object if found, otherwise `None`.

#### `delete_student(self, roll_no: str) -> bool`
* **Description:** Removes a student from the active directory and updates persistent storage.
* **Parameters:**
  - `roll_no` (str): Target roll number to remove.
* **Returns:** `True` if successfully deleted, `False` if record was not found.

#### `get_class_statistics(self) -> Optional[Dict[str, Any]]`
* **Description:** Calculates summary statistics for all active student records.
* **Returns:** A dictionary containing:
  - `count` (int): Total students.
  - `mean` (float): Average class percentage.
  - `median` (float): Median class percentage.
  - `std_dev` (float): Standard deviation of percentages.
  - `passed` (int): Count of students with percentage $\ge 50.0\%$.
  - `failed` (int): Count of students with percentage $< 50.0\%$.
  - `pass_rate` (float): Percentage of students passed.
  - Returns `None` if the database is empty.

#### `generate_ascii_histogram(self) -> str`
* **Description:** Builds a text-based ASCII histogram showing grade frequency.
* **Returns:** A multi-line string containing the formatted bar chart.

---

## 2. Core Search and Sort Algorithms (`algorithms.py`)

#### `binary_search_iterative(arr: List[Any], target: Any) -> int`
* **Description:** Performs iterative binary search on a pre-sorted list.
* **Parameters:**
  - `arr` (List[Any]): Pre-sorted list of comparable items.
  - `target` (Any): Target value to find.
* **Returns:** List index of `target` if found, otherwise `-1`.

#### `binary_search_recursive(arr: List[Any], target: Any, left: int = 0, right: Optional[int] = None) -> int`
* **Description:** Performs recursive binary search on a pre-sorted list.
* **Parameters:**
  - `arr` (List[Any]): Pre-sorted list.
  - `target` (Any): Target value.
  - `left` (int): Starting search index. Defaults to `0`.
  - `right` (int): Ending search index. Defaults to `len(arr) - 1`.
* **Returns:** Index of `target` if found, otherwise `-1`.

#### `merge_sort(arr: List[Any]) -> List[Any]`
* **Description:** Performs a stable Merge Sort, returning a new sorted copy.
* **Parameters:**
  - `arr` (List[Any]): List of comparable elements.
* **Returns:** A new sorted list.

#### `dijkstra(graph: Dict[Any, List[Tuple[Any, float]]], start: Any) -> Tuple[Dict[Any, float], Dict[Any, Optional[Any]]]`
* **Description:** Computes single-source shortest path weights using a min-heap priority queue.
* **Parameters:**
  - `graph` (Dict[Any, List[Tuple[Any, float]]]): Adjacency list: `{node: [(neighbor, edge_weight)]}`.
  - `start` (Any): Starting node.
* **Returns:** A tuple of:
  - `distances` (Dict[Any, float]): Shortest distance from `start` to each node.
  - `predecessors` (Dict[Any, Optional[Any]]): Predecessor map for path reconstruction.

#### `reconstruct_path(predecessors: Dict[Any, Optional[Any]], start: Any, end: Any) -> List[Any]`
* **Description:** Traces the predecessor map backward to rebuild the shortest path.
* **Parameters:**
  - `predecessors` (Dict[Any, Optional[Any]]): Predecessor dictionary.
  - `start` (Any): Starting node.
  - `end` (Any): Target ending node.
* **Returns:** An ordered list of nodes from `start` to `end`. Returns `[]` if no path exists.

---

## 3. High-Performance Array Intersection (`array_intersection_optimized.py`)

#### `get_intersection_optimized(list_a: List[Any], list_b: List[Any]) -> List[Any]`
* **Description:** Intersects two unsorted lists using a hash-set for optimal linear complexity.
* **Parameters:**
  - `list_a` (List[Any]): First list of items.
  - `list_b` (List[Any]): Second list of items.
* **Returns:** A list of unique intersecting elements.
