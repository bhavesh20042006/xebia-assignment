# debugged_code.py
# Corrected, production-grade version of the buggy script.
# Manually refined to prevent indexing errors, built-in shadowing, and division by zero.

from typing import List, Optional

def calculate_average(numbers: List[float]) -> Optional[float]:
    """
    Calculates the arithmetic mean of a list of numbers.
    
    This function is safe from:
    1. IndexError: Uses idiomatic direct element iteration.
    2. ZeroDivisionError: Explicitly handles empty lists, returning None.
    3. Shadowing: Renames 'sum' accumulator to 'total_sum' to protect the built-in function.

    Args:
        numbers: A list containing integer or float numerical values.

    Returns:
        The calculated average (float) if the list has elements, otherwise None.
    """
    # Defensive programming: Check if the list is empty to prevent division by zero
    if not numbers:
        print("Warning: Cannot calculate average of an empty list.")
        return None
        
    total_sum: float = 0.0
    
    # Pythonic direct element iteration (avoids off-by-one indices)
    for num in numbers:
        total_sum += num
        
    average: float = total_sum / len(numbers)
    return average

def main():
    # Test dataset
    dataset = [1, 2, 3, 4, 5]
    
    print("Dataset:", dataset)
    avg = calculate_average(dataset)
    
    if avg is not None:
        print(f"Average: {avg:.2f}")
    else:
        print("Average: N/A")
        
    # Verify behavior on an empty dataset (boundary check)
    empty_dataset = []
    print("\nEmpty Dataset:", empty_dataset)
    empty_avg = calculate_average(empty_dataset)
    print("Average:", empty_avg)

if __name__ == '__main__':
    main()
