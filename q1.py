#Create a function called swap
def swap(x, y):

    # Check if both are numbers
    if not (isinstance(x, (int, float)) and isinstance(y, (int, float))):
        return -1

    # Swap values
    x, y = y, x

    print("x =", x)
    print("y =", y)


# Test cases
print(swap("Apple", 10))
swap(9, 17)

