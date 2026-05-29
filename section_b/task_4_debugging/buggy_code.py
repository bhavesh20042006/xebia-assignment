# buggy_code.py
# Raw buggy Python code provided in the assignment description.
# Used for manually and AI-assisted debugging tasks.

numbers = [1,2,3,4,5]
sum = 0 
 
for i in range(0, len(numbers)+1): 
    sum += numbers[i] 
 
print("Average:", sum/0)
