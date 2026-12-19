
# Bubble Sort Program

numbers = [64, 34, 25, 12, 22, 11, 90]

# Calculate the length of the list
n = len(numbers)

# Outer loop: Number of passes
for i in range(n):

    # Inner loop: Compare adjacent elements
    for j in range(n - i - 1):

        # Check whether swapping is required
        if numbers[j] > numbers[j + 1]:

            # Swap the elements
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

# Print the sorted list
print("Sorted List:", numbers)
