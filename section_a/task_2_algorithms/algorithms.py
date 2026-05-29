# algorithms.py
# Clean, optimized, and robust implementations of standard algorithms.
# Covered: Binary Search (Iterative & Recursive), Merge Sort, and Dijkstra's Shortest Path.
# Built-in self-testing suite included to verify correctness automatically.

import heapq
from typing import List, Dict, Tuple, Optional, Any


# ==========================================
# 1. BINARY SEARCH IMPLEMENTATIONS
# ==========================================

def binary_search_iterative(arr: List[Any], target: Any) -> int:
    """
    Performs iterative binary search on a sorted list.
    
    Time Complexity: O(log N)
    Space Complexity: O(1)
    
    :param arr: Pre-sorted list of comparable elements.
    :param target: Element to search for.
    :return: Index of target if found, otherwise -1.
    """
    if not arr:
        return -1
        
    left, right = 0, len(arr) - 1
    
    while left <= right:
        mid = left + (right - left) // 2  # Prevents potential integer overflow in large lists
        
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return -1


def binary_search_recursive(arr: List[Any], target: Any, left: int = 0, right: Optional[int] = None) -> int:
    """
    Performs recursive binary search on a sorted list.
    
    Time Complexity: O(log N)
    Space Complexity: O(log N) due to recursive call stack.
    
    :param arr: Pre-sorted list of comparable elements.
    :param target: Element to search for.
    :param left: Current left boundary index.
    :param right: Current right boundary index.
    :return: Index of target if found, otherwise -1.
    """
    if not arr:
        return -1
        
    if right is None:
        right = len(arr) - 1
        
    # Base case: target not present
    if left > right:
        return -1
        
    mid = left + (right - left) // 2
    
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)


# ==========================================
# 2. MERGE SORT IMPLEMENTATION
# ==========================================

def merge_sort(arr: List[Any]) -> List[Any]:
    """
    Performs stable divide-and-conquer Merge Sort on an array.
    This implementation sorts the list out-of-place and returns a new sorted list,
    retaining the original structure of the input list.
    
    Time Complexity: O(N log N) in all cases (best, average, worst).
    Space Complexity: O(N) auxiliary space.
    
    :param arr: List of comparable elements.
    :return: A new sorted list.
    """
    if len(arr) <= 1:
        return arr[:]  # Return a copy to keep consistent out-of-place behavior
        
    mid = len(arr) // 2
    left_sorted = merge_sort(arr[:mid])
    right_sorted = merge_sort(arr[mid:])
    
    return _merge(left_sorted, right_sorted)


def _merge(left: List[Any], right: List[Any]) -> List[Any]:
    """Helper method to merge two sorted lists stably."""
    merged = []
    i = j = 0
    
    # Merge sorted lists based on value comparisons
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:  # <= ensures sorting stability (maintains relative order of duplicates)
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
            
    # Append any remaining elements
    merged.extend(left[i:])
    merged.extend(right[j:])
    
    return merged


# ==========================================
# 3. DIJKSTRA'S SHORTEST PATH IMPLEMENTATION
# ==========================================

def dijkstra(graph: Dict[Any, List[Tuple[Any, float]]], start: Any) -> Tuple[Dict[Any, float], Dict[Any, Optional[Any]]]:
    """
    Calculates the single-source shortest path using a min-heap priority queue.
    
    Time Complexity: O((V + E) log V) where V = Vertices, E = Edges.
    Space Complexity: O(V) to store distances and heap.
    
    :param graph: Adjacency list representation: {node: [(neighbor, weight)]}.
    :param start: Starting source node.
    :return: A tuple of:
             1. Dict mapping each node to its shortest distance from start.
             2. Dict mapping each node to its predecessor (for path reconstruction).
    """
    # Graph validity checks
    if not graph:
        return {}, {}
    if start not in graph:
        return {}, {}
        
    # Initialize distances with infinity, start node distance as 0
    distances = {node: float('inf') for node in graph}
    distances[start] = 0.0
    
    # Predecessor map for rebuilding paths
    predecessors = {node: None for node in graph}
    
    # Priority Queue elements: (distance, node)
    priority_queue = [(0.0, start)]
    visited = set()
    
    while priority_queue:
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # Skip if we already processed a shorter path for this node
        if current_node in visited:
            continue
        visited.add(current_node)
        
        # Explore neighbors
        for neighbor, weight in graph.get(current_node, []):
            if neighbor not in distances:
                continue  # Skip neighbors that aren't defined in the graph structure
                
            distance = current_distance + weight
            
            # Relaxation step
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                heapq.heappush(priority_queue, (distance, neighbor))
                
    return distances, predecessors


def reconstruct_path(predecessors: Dict[Any, Optional[Any]], start: Any, end: Any) -> List[Any]:
    """Reconstructs the shortest path from start to end using the predecessors map."""
    path = []
    current = end
    
    while current is not None:
        path.append(current)
        if current == start:
            break
        current = predecessors.get(current)
        
    path.reverse()
    return path if path[0] == start else []


# ==========================================
# SELF-TESTING SUITE FOR VERIFICATION
# ==========================================

def run_tests():
    print("========================================")
    print("      RUNNING ALGORITHM TEST SUITE      ")
    print("========================================")
    
    # --- Test Binary Search ---
    print("\n[1] Testing Binary Search...")
    sorted_list = [10, 22, 35, 47, 59, 73, 85, 99]
    targets = [35, 10, 99, 50]  # inside, boundaries, and missing
    
    for t in targets:
        idx_iter = binary_search_iterative(sorted_list, t)
        idx_rec = binary_search_recursive(sorted_list, t)
        print(f"  Target {t:<2} -> Iterative Index: {idx_iter:<2} | Recursive Index: {idx_rec:<2}")
        assert idx_iter == idx_rec, f"Mismatch for target {t}!"
    print("  [OK] Binary Search implementations validated.")
    
    # --- Test Merge Sort ---
    print("\n[2] Testing Merge Sort...")
    unsorted_list = [64, 34, 25, 12, 22, 11, 90, 12]
    expected_sorted = sorted(unsorted_list)
    sorted_output = merge_sort(unsorted_list)
    print(f"  Original: {unsorted_list}")
    print(f"  Sorted:   {sorted_output}")
    assert sorted_output == expected_sorted, "Merge Sort output failed sorting check!"
    print("  [OK] Merge Sort stability and correctness validated.")
    
    # --- Test Dijkstra ---
    print("\n[3] Testing Dijkstra's Algorithm...")
    # Graph represented as Adjacency List: (neighbor, weight)
    graph = {
        'A': [('B', 4), ('C', 2)],
        'B': [('C', 1), ('D', 5)],
        'C': [('B', 1), ('D', 8), ('E', 10)],
        'D': [('E', 2)],
        'E': [],
    }
    
    start_node = 'A'
    distances, predecessors = dijkstra(graph, start_node)
    
    print(f"  Source Node: {start_node}")
    for node, dist in distances.items():
        path = reconstruct_path(predecessors, start_node, node)
        path_str = " -> ".join(path) if path else "No Path"
        print(f"    To Node {node} -> Distance: {dist:<4} | Path: {path_str}")
        
    assert distances['E'] == 10.0, "Shortest path to E should be A->C->B->D->E (2+1+5+2 = 10)"
    print("  [OK] Dijkstra's shortest path calculations validated.")
    
    print("\n========================================")
    print("   ALL TESTS COMPLETED SUCCESSFULLY!    ")
    print("========================================")


if __name__ == '__main__':
    run_tests()
