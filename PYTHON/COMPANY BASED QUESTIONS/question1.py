# Creating plus pattern in python
def print_plus_pattern(n):
    if n < 1:
        print("Invalid input. Please enter a positive integer.")
        return

    # Calculate the size of the pattern
    size = n * 2 - 1

    # Create the pattern
    for i in range(size):
        for j in range(size):
            if i == n - 1 or j == n - 1:  # Middle row or middle column
                print("*", end="")
            else:
                print(" ", end="")
        print()  # New line after each row

n = int(input("Enter a positive integer: "))
print_plus_pattern(n)