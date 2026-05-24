# Create a function that adds a new key/value into a dictionary.
# Checks if a key already exists in a dictionary. 
# If it exists, prints the old value, updates it, and returns the updated dictionary.
# Key summary:
    # Receive dictionary + key + value
    # Check whether key already exists
    # If it exists → print old value
    # Add/update the key with the new value
    # Return updated dictionary


def update_dictionary(dct, key, value):

    # Check whether key already exists
    if key in dct:
        print("Original value:", dct[key])

    # Add or update key-value pair
    dct[key] = value

    return dct


# Task 2: Invoke function

print(update_dictionary({}, "name", "Alice"))

print(update_dictionary({"age":25}, "age", 26))