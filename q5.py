"""
    Task 1
    - Create a function to check if the number (num) is divisible by another number (divisor).
    - Both num and divisor must be numeric.
    - Return True if num is divisible by divisor, False otherwise.
"""
# Key summary:
    #     Receive num and divisor
    #     Check both are numbers
    #     Prevent divide-by-zero issue
    #     Find remainder using %
    #     If remainder = 0 → return True
    #     Else → return False

def check_divisible(num, divisor):

    # Check if both inputs are numeric
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return -1

    # Avoid division by zero
    if divisor == 0:
        return False

    # Check divisibility
    if num % divisor == 0:
        return True
    else:
        return False


# Test cases

print(check_divisible(10, 2))
print(check_divisible(10, 3))
print(check_divisible(15, 5))