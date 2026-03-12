"""
This program compares the performance of two divide-and-conquer algorithms:
Merge Sort and Quick Sort.

The algorithms are tested using three types of datasets:
1. Random data
2. Sorted data
3. Reverse sorted data

Performance metrics recorded:
- Execution time
- Memory usage
"""

import random
import time
import tracemalloc

from merge_sort import merge_sort
from quick_sort import quick_sort


def generate_datasets(size):
    """
    Generates different types of datasets.

    Parameters:
    size (int): Number of elements in dataset

    Returns:
    tuple: random_data, sorted_data, reverse_data
    """

    # Generate random dataset
    random_data = [random.randint(1, 1000000) for _ in range(size)]

    # Create sorted dataset
    sorted_data = sorted(random_data)

    # Create reverse sorted dataset
    reverse_data = sorted(random_data, reverse=True)

    return random_data, sorted_data, reverse_data


def test_algorithm(algorithm, data):
    """
    Measures execution time and memory usage of a sorting algorithm.

    Parameters:
    algorithm (function): Sorting algorithm to test
    data (list): Dataset to sort

    Returns:
    tuple: execution_time, peak_memory
    """

    # Start tracking memory usage
    tracemalloc.start()

    # Record start time
    start_time = time.perf_counter()

    # Run sorting algorithm
    algorithm(data.copy())

    # Record end time
    end_time = time.perf_counter()

    # Capture memory usage
    current, peak_memory = tracemalloc.get_traced_memory()

    # Stop memory tracking
    tracemalloc.stop()

    execution_time = end_time - start_time

    return execution_time, peak_memory


# Dataset sizes for testing
sizes = [1000, 5000, 10000, 50000, 100000]


# Run experiments
for size in sizes:

    print(f"\nTesting dataset size: {size}")

    random_data, sorted_data, reverse_data = generate_datasets(size)

    datasets = {
        "Random Data": random_data,
        "Sorted Data": sorted_data,
        "Reverse Sorted Data": reverse_data
    }

    for name, data in datasets.items():

        print(f"\nDataset Type: {name}")

        # Test Merge Sort
        merge_time, merge_memory = test_algorithm(merge_sort, data)

        # Test Quick Sort
        quick_time, quick_memory = test_algorithm(quick_sort, data)

        print(f"Merge Sort -> Time: {merge_time:.6f} sec | Memory: {merge_memory} bytes")
        print(f"Quick Sort -> Time: {quick_time:.6f} sec | Memory: {quick_memory} bytes")
