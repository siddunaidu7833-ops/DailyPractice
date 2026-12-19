
# Binary Search in Python

def binary_search(arr, target):

    # Initialize the starting and ending indexes
    left = 0
    right = len(arr) - 1

    # Continue searching while the search space exists
    while left <= right:

        # Find the middle index
        mid = (left + right) // 2

        # Check if the middle element is the target
        if arr[mid] == target:
            return mid  # Return the index if found

        # If target is greater, search the right half
        elif arr[mid] < target:
            left = mid + 1

        # If target is smaller, search the left half
        else:
            right = mid - 1

    # Return -1 if target is not found
    return -1


# Main program
numbers = [10, 20, 30, 40, 50, 60, 70, 80, 90]

target = 50

# Call the binary search function
result = binary_search(numbers, target)

# Display the result
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
