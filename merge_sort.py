"""
This program implements the Merge Sort algorithm using the divide-and-conquer
approach. The array is divided into smaller subarrays, sorted recursively,
and then merged back together in sorted order.
"""

def merge_sort(arr):
    """
    Recursively sorts an array using the merge sort algorithm.

    Parameters:
    arr (list): List of elements to be sorted

    Returns:
    list: Sorted list
    """

    # Base case: if the list has 1 or fewer elements, it is already sorted
    if len(arr) <= 1:
        return arr

    # Find the middle index to divide the array into two halves
    mid = len(arr) // 2

    # Recursively sort the left half
    left_half = merge_sort(arr[:mid])

    # Recursively sort the right half
    right_half = merge_sort(arr[mid:])

    # Merge the two sorted halves
    return merge(left_half, right_half)


def merge(left, right):
    """
    Merges two sorted lists into one sorted list.

    Parameters:
    left (list): Sorted left half
    right (list): Sorted right half

    Returns:
    list: Merged sorted list
    """

    merged = []
    i = 0
    j = 0

    # Compare elements from both lists and append the smaller one
    while i < len(left) and j < len(right):

        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Add remaining elements (if any)
    merged.extend(left[i:])
    merged.extend(right[j:])

    return merged
