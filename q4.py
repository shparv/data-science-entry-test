#Create a function that reverses the string and return nd print reveresed string
# Key summary:
    # Receive the input string
    # Check if input is actually a string
    # Reverse the string using slicing ([::-1])
    # Return the reversed string
    # Print the result


def string_reverse(s):

    # Check if input is a string
    if not isinstance(s, str):
        return -1

    # Reverse the string
    reversed_string = s[::-1]

    # Return reversed string
    return reversed_string


# Task 2: Invoke function

print(string_reverse("Hello World"))

print(string_reverse("Python"))