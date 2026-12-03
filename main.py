# This function has been refactored.
# A basic bubble sort function
def bubble_sort(arr):
    """Sort a list in ascending order using an optimized bubble sort."""
    n = len(arr)

    while n > 1:
        new_n = 0
        for i in range(n - 1):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                new_n = i + 1

        n = new_n

    return arr

# This function has been simplified.
def sum_of_squares(arr):
    """Return the sum of the squares of the values in arr."""
    return sum(number * number for number in arr)
