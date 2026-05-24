"""
#Task1: 
Create a function that finds the first negative number in a list (lst).
 - Return the first negative number if found, otherwise return "No Negatives"
 -- Use a while loop to implement this
# Task 2 
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8] 
# # - [2, 10, 7, 0]

"""

# Key summary:
    # Start at first item (i=0)
    # Use while loop to move through list
    # Check each number
    # If number < 0 → return immediately
    # Else move to next position
    # If entire list checked → return "No negatives"

def find_first_negative(lst):

    # Start at first position
    i = 0

    # Continue while index is inside list
    while i < len(lst):

        # Check if current number is negative
        if lst[i] < 0:
            return lst[i]

        # Move to next position
        i += 1

    # No negative numbers found
    return "No negatives"


# Task 2: Invoke function

print(find_first_negative([3, 5, -1, 7, -2, 8]))

print(find_first_negative([2, 10, 7, 0]))