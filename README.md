# MSCS532 Assignment 2  
## Implementing and Comparing Divide-and-Conquer Algorithms

This repository contains the Python implementation and performance comparison of two divide-and-conquer sorting algorithms:

- Merge Sort  
- Quick Sort  

The goal is to analyze the performance of these algorithms by running them on different types of datasets and measuring their execution time and memory usage.

---

## Prerequisites

Before running the program, make sure the following software is installed:

**Python 3.x**

Check your Python installation:

```bash
python3 --version
```

This project only uses built-in Python libraries:
- random
- time
- tracemalloc

---
## Clone the Repository

Clone the repository using the following command:

```bash
git clone https://github.com/sranabhat51358/MSCS532_Assignment2.git
```
Navigate into the project directory:
```bash
cd MSCS532_Assignment2
```

---

## Running the Performance Test

Run the performance comparison using:
```bash
python3 performance_test.py
```

This script will:

- Generate datasets of sizes: 1000, 5000, 10000, 50000, 100000
- Create three dataset types:
  - Random data
  - Sorted data
  - Reverse sorted data
- Run Merge Sort and Quick Sort on each dataset
- Measure execution time and memory usage
- Print the results to the terminal

---

### Expected Output
```bash
Testing dataset size: 1000

Dataset Type: Random Data
Merge Sort -> Time: 0.003840 sec | Memory: 26032 bytes
Quick Sort -> Time: 0.002321 sec | Memory: 57320 bytes

Dataset Type: Sorted Data
Merge Sort -> Time: 0.002417 sec | Memory: 28064 bytes
Quick Sort -> Time: 0.001366 sec | Memory: 32992 bytes

Dataset Type: Reverse Sorted Data
Merge Sort -> Time: 0.002359 sec | Memory: 28064 bytes
Quick Sort -> Time: 0.001300 sec | Memory: 33016 bytes

Testing dataset size: 5000

Dataset Type: Random Data
Merge Sort -> Time: 0.029265 sec | Memory: 123888 bytes
Quick Sort -> Time: 0.008783 sec | Memory: 206744 bytes

Dataset Type: Sorted Data
Merge Sort -> Time: 0.017532 sec | Memory: 140064 bytes
Quick Sort -> Time: 0.006740 sec | Memory: 165776 bytes

Dataset Type: Reverse Sorted Data
Merge Sort -> Time: 0.018069 sec | Memory: 140064 bytes
Quick Sort -> Time: 0.006681 sec | Memory: 165888 bytes

Testing dataset size: 10000

Dataset Type: Random Data
Merge Sort -> Time: 0.066563 sec | Memory: 248896 bytes
Quick Sort -> Time: 0.018756 sec | Memory: 484368 bytes

Dataset Type: Sorted Data
Merge Sort -> Time: 0.039656 sec | Memory: 280064 bytes
Quick Sort -> Time: 0.013650 sec | Memory: 329456 bytes

Dataset Type: Reverse Sorted Data
Merge Sort -> Time: 0.041064 sec | Memory: 280064 bytes
Quick Sort -> Time: 0.013634 sec | Memory: 329568 bytes

Testing dataset size: 50000

Dataset Type: Random Data
Merge Sort -> Time: 0.443893 sec | Memory: 1282472 bytes
Quick Sort -> Time: 0.110228 sec | Memory: 2396152 bytes

Dataset Type: Sorted Data
Merge Sort -> Time: 0.251266 sec | Memory: 1400064 bytes
Quick Sort -> Time: 0.074358 sec | Memory: 1664352 bytes

Dataset Type: Reverse Sorted Data
Merge Sort -> Time: 0.260836 sec | Memory: 1400064 bytes
Quick Sort -> Time: 0.076121 sec | Memory: 1664376 bytes

Testing dataset size: 100000

Dataset Type: Random Data
Merge Sort -> Time: 1.008714 sec | Memory: 2526816 bytes
Quick Sort -> Time: 0.226757 sec | Memory: 5007752 bytes

Dataset Type: Sorted Data
Merge Sort -> Time: 0.554934 sec | Memory: 2800064 bytes
Quick Sort -> Time: 0.150734 sec | Memory: 3353024 bytes

Dataset Type: Reverse Sorted Data
Merge Sort -> Time: 0.578705 sec | Memory: 2800064 bytes
Quick Sort -> Time: 0.153087 sec | Memory: 3353048 bytes
```