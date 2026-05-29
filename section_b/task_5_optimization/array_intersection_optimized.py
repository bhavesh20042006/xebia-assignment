# array_intersection_optimized.py
# Optimized array intersection using Hash-Set lookups.
# Demonstrates O(N + M) linear-time execution and features a benchmark comparison.

import time
import random
from typing import List, Any
from array_intersection_brute_force import get_intersection_brute_force

def get_intersection_optimized(list_a: List[Any], list_b: List[Any]) -> List[Any]:
    """
    Finds the intersection of two lists using a Hash-Set lookup approach.
    
    Time Complexity: O(N + M) where N = len(list_a) and M = len(list_b).
    Space Complexity: O(N + U) where N is memory for the set and U is unique results.
    
    Args:
        list_a: The first input list.
        list_b: The second input list.

    Returns:
        A list of elements common to both input lists, excluding duplicates.
    """
    # Convert list_a to a set: O(N) time and space
    set_a = set(list_a)
    
    # Use a set for intersection results to prevent duplicate checks and entries: O(1) average lookup
    intersection_set = set()
    
    # Iterate through list_b: O(M) operations
    for item in list_b:
        if item in set_a:  # Hash table lookup is O(1) on average
            intersection_set.add(item)
            
    # Convert back to a list to match the requested output structure: O(U)
    return list(intersection_set)

def main():
    print("=================================================")
    print("    ARRAY INTERSECTION OPTIMIZATION BENCHMARK   ")
    print("=================================================")
    
    # 1. Warm-up and Verify Correctness
    print("Verifying algorithmic equivalence on a small sample...")
    sample_a = [1, 2, 2, 3, 4, 99]
    sample_b = [2, 3, 5, 99]
    
    res_bf = sorted(get_intersection_brute_force(sample_a, sample_b))
    res_opt = sorted(get_intersection_optimized(sample_a, sample_b))
    
    assert res_bf == res_opt, f"Equivalence failed! BF: {res_bf} | Opt: {res_opt}"
    print("  [OK] Small sample correctness check passed.")
    
    # 2. Large Scale Benchmarking
    print("\nGenerating large datasets...")
    # Generate 20,000 integers to demonstrate execution differences clearly
    random.seed(42)
    large_list_a = [random.randint(1, 30000) for _ in range(20000)]
    large_list_b = [random.randint(15000, 45000) for _ in range(20000)]
    
    print(f"  List A Size: {len(large_list_a)} elements")
    print(f"  List B Size: {len(large_list_b)} elements")
    
    # Run Brute Force Benchmark
    print("\n--- Running Brute Force O(N * M) ---")
    print("  Executing nested loop search... please wait...")
    bf_start = time.perf_counter()
    bf_result = get_intersection_brute_force(large_list_a, large_list_b)
    bf_end = time.perf_counter()
    bf_time_ms = (bf_end - bf_start) * 1000
    print(f"  [SUCCESS] Brute Force completed in: {bf_time_ms:.2f} ms")
    print(f"  Intersection elements count: {len(bf_result)}")
    
    # Run Optimized Hash-Set Benchmark
    print("\n--- Running Hash-Set Optimized O(N + M) ---")
    opt_start = time.perf_counter()
    opt_result = get_intersection_optimized(large_list_a, large_list_b)
    opt_end = time.perf_counter()
    opt_time_ms = (opt_end - opt_start) * 1000
    print(f"  [SUCCESS] Optimized completed in: {opt_time_ms:.2f} ms")
    print(f"  Intersection elements count: {len(opt_result)}")
    
    # Verify match on large outputs
    assert sorted(bf_result) == sorted(opt_result), "Equivalence failed on large dataset!"
    
    # Calculate performance gain ratio
    ratio = bf_time_ms / opt_time_ms if opt_time_ms > 0 else float('inf')
    
    print("\n=================================================")
    print("             COMPLEXITY PROFILE SUMMARY          ")
    print("=================================================")
    print(f"  Brute Force Execution Time: {bf_time_ms:10.2f} ms")
    print(f"  Optimized Execution Time:   {opt_time_ms:10.2f} ms")
    print(f"  Algorithm Performance Gain: {ratio:10.2f}x speedup")
    print("=================================================")

if __name__ == '__main__':
    main()
