# DBMS Indexing: Architectural Principles and Computational Mechanics

This document serves as a comprehensive technical reference on **Database Management System (DBMS) Indexing**. It analyzes the mechanical limitations of linear disk scanning and explains how self-balancing multi-way search trees (B-Trees and B+ Trees) optimize data retrieval.

---

## 1. The Core Problem: Why Databases Require Indexing

In a standard relational database table, records are stored sequentially in disk pages. Without indexing, executing a query like `SELECT * FROM users WHERE age = 27` requires the database engine to perform a **Full Table Scan (Sequential Scan)**.
- **Mechanics:** The query optimizer reads every disk page from memory, scans every record row by row, and compares the filter criteria.
- **Computational Complexity:** If the table contains $N$ rows, the time complexity is **$O(N)$** (linear time).
- **Physical Bottleneck:** Disk Input/Output (I/O) is the slowest operation in database systems. Reading thousands of unsorted disk pages to find a single record creates significant CPU and hardware latency.

---

## 2. Theoretical Solution: The Database Index

An **Index** is an auxiliary data structure that is physically separated from the actual table rows. It stores the values of indexed columns alongside **row identifiers (RIDs) / pointers** to the physical location of the corresponding row on disk.
- **Function:** By searching the smaller, ordered index first, the database engine locates the exact memory page of the matching record, reducing disk reads.
- **Operational Complexity:** Reduces search time from $O(N)$ (linear) to **$O(\log N)$** (logarithmic) or $O(1)$ (constant for Hash indexing).

---

## 3. Self-Balancing Tree Structures: B-Trees vs. B+ Trees

Most modern database storage engines (such as MySQL InnoDB or PostgreSQL) utilize **B+ Trees** as their primary indexing structure.

### A. The B-Tree Structure
A **B-Tree (Balanced Tree)** is a self-balancing, multi-way search tree.
- **Characteristics:**
  - Nodes can have more than two children (unlike binary search trees).
  - Every node contains keys, child pointers, and the actual **data pointers / records**.
- **Limitation:** Since actual data pointers are scattered across both leaf and internal nodes, range queries (e.g. `WHERE age BETWEEN 20 AND 30`) require traversing up and down the tree branches recursively, which is slow for disk page retrieval.

### B. The B+ Tree Structure (The Industry Standard)
A **B+ Tree** is an optimized variant of the B-Tree designed specifically for disk-based storage engines.
- **Key Modifications:**
  - **Internal Nodes:** Only store keys and child page pointers. They contain **no actual data records**.
  - **Leaf Nodes:** Store all actual data records or record RIDs.
  - **Sequential Linked List:** All leaf nodes are linked sequentially from left to right using a **doubly linked list**.

| Feature | B-Tree | B+ Tree |
| :--- | :--- | :--- |
| **Data Storage Location** | Stored in both internal and leaf nodes. | Stored **strictly in leaf nodes**. |
| **Internal Node Payload** | Large (keys, child pointers, data). | Small (keys, child pointers only). |
| **Branch Factor / Fan-out** | Low (fewer keys fit in a disk page). | **High** (more keys fit, making the tree wider and shorter). |
| **Range Search Efficiency** | Poor (requires recursive tree traversal). | **Excellent** (linear traversal via doubly linked leaf list). |

* **Why high fan-out matters:** A database page has a fixed size (e.g., 16KB in InnoDB). Because B+ Tree internal nodes hold no data, they can store thousands of keys per page. A tree height of just 3 or 4 can index billions of rows, meaning a query requires at most 3 or 4 disk I/O operations.

---

## 4. Clustered vs. Non-Clustered Indexes

Database indexing is divided into two structural categories based on physical disk layout:

### A. Clustered Indexes (Primary Index)
- **Mechanics:** A clustered index determines the **physical, sequential order** in which the actual data rows are sorted and stored on disk.
- **Properties:**
  - There can only be **one clustered index per table** (since records can only be physically sorted in one way).
  - The leaf nodes of a clustered index contain the **actual database rows**.
  - Commonly automatically mapped to the table's `PRIMARY KEY`.

### B. Non-Clustered Indexes (Secondary Index)
- **Mechanics:** A secondary index is a separate, isolated lookup structure.
- **Properties:**
  - There can be **multiple non-clustered indexes** per table.
  - The leaf nodes of a non-clustered index store the indexed column values alongside a **pointer / key** to the clustered index row.
  - Querying via a non-clustered index requires a two-step process: search the non-clustered index, retrieve the clustered key, and perform a **Key Lookup (Bookmark Lookup)** to read the actual data page from the clustered index.

---

## 5. Operations and Algorithmic Complexities

| Operation | Without Index | B+ Tree Index | Hash Index |
| :--- | :--- | :--- | :--- |
| **Point Query (`col = val`)** | $O(N)$ (Linear scan) | $O(\log N)$ (Logarithmic tree descent) | $O(1)$ (Direct hash bucket jump) |
| **Range Query (`col > val`)** | $O(N)$ (Linear scan) | $O(\log N + K)$ (Tree descent + sequential list traversal) | $O(N)$ (Unordered hash requires scan) |
| **Insertion (`INSERT`)** | $O(1)$ (Append to end of heap) | $O(\log N)$ (Includes leaf search and node splits) | $O(1)$ (Average hash bucket append) |
| **Deletion (`DELETE`)** | $O(N)$ (Search row + delete) | $O(\log N)$ (Includes leaf search and node merges) | $O(1)$ (Search hash key + delete) |
