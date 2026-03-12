"""
This program implements the Quick Sort algorithm using the divide-and-conquer
strategy. It selects a pivot element and partitions the array into smaller
elements and larger elements around the pivot.
"""

def quick_sort(arr):
    """
    Recursively sorts an array using quick sort.

    Parameters:
    arr (list): List of elements to be sorted

    Returns:
    list: Sorted list
    """

    # Base case: arrays with 0 or 1 element are already sorted
    if len(arr) <= 1:
        return arr

    # Select the middle element as the pivot
    pivot = arr[len(arr) // 2]

    # Partition the array into three lists
    left = []     # elements smaller than pivot
    middle = []   # elements equal to pivot
    right = []    # elements greater than pivot

    for element in arr:

        if element < pivot:
            left.append(element)

        elif element > pivot:
            right.append(element)

        else:
            middle.append(element)

    # Recursively sort left and right partitions
    return quick_sort(left) + middle + quick_sort(right)
