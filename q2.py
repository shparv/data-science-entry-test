# Create a function that looks through a list, finds a specific value,
# replaces every occurrence with another value, and returns the updated list
#Mainly:
    # 1. Receive list + value to find + replacement value
    # 2. Verify input is a list
    # 3. Visit each item one by one
    # 4. If match found → replace it
    # 5. Return updated list
def find_and_replace(lst, find_val, replace_val):

    # Check if input is a list
    if not isinstance(lst, list):
        return -1

    # Replace values
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val

    return lst


# Task 2: Invoke function

print(find_and_replace([1,2,3,4,2,2], 2, 5))

print(find_and_replace(
    ["apple","banana","apple"],
    "apple",
    "orange"
))