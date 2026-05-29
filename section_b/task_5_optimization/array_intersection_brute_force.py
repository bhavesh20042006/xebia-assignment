# array_intersection_brute_force.py
# Brute-force intersection of two lists using nested loops.
# Illustrates a standard O(N * M) time complexity performance bottleneck.

from typing import List, Any

def get_intersection_brute_force(list_a: List[Any], list_b: List[Any]) -> List[Any]:
    """
    Finds the intersection of two lists using a nested loop brute-force search.
    
    Time Complexity: O(N * M) where N = len(list_a) and M = len(list_b).
    Space Complexity: O(U) where U = count of unique intersecting elements.
    
    Args:
        list_a: The first input list.
        list_b: The second input list.

    Returns:
        A list of elements common to both input lists, preserving duplicates' exclusion.
    """
    intersection = []
    
    # Outer Loop: Runs N times
    for item in list_a:
        # Inner Loop: 'item in list_b' scans list_b, running up to M times
        if item in list_b:
            # Duplication Check: 'item not in intersection' scans the results list, running up to U times
            if item not in intersection:
                intersection.append(item)
                
    return intersection
