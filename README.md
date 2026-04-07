# Performance Notes and Task Summaries

## Big O Notation
- Big O notation describes how the runtime (or performance) of an algorithm grows as the input size increases.
- It describes how an algorithm’s execution time scales as the input size increases.
- Linear search → O(N)
- Binary search → O(log N)
- Big O ignores constants and small differences:
  - O(2N) → still O(N)
  - O(N + 100) → still O(N)

---

## Task Summaries and Optimization Notes

### Task 1
- Replace expensive arithmetic operation with simpler ones.
- Bit shifts are theoretically faster at hardware level, but in Python, they are not faster due to interpreter overhead.
- Such optimizations are ineffective in Python and reduce readability without performance gain.

### Task 2
- Avoid recalculating the same expression multiple times.
- Move repeated calculations outside the loop to eliminate redundant work and reduce expensive operations.
- Reducing repeated computations significantly improves performance.

### Task 3
- Move calculations that don’t change outside the loop.
- Removes redundant function calls by moving constant expressions outside the loop.
- Avoid calling expensive functions inside loops when inputs don’t change.

### Task 4
- Reduce loop overhead by processing multiple elements per iteration.
- Processing 2 elements per iteration instead of 1, adding an extra if condition.
- Manual loop unrolling is not beneficial in Python; it increases overhead due to interpreter work and makes bytecode more complex.

### Task 5
- Access memory sequentially to improve cache usage.
- Baseline accesses every 100th element; optimized accesses the first 50 elements sequentially.
- Sequential memory access improves CPU cache efficiency, reducing memory access time and cache misses.
- Memory access patterns can significantly affect performance, even if computation is the same.

### Task 6
- Compares Python list vs array.array.
- array.array stores data more compactly, but accessing elements requires conversion to Python int.
- Arrays are more memory efficient, but slower in Python due to element conversion overhead.
- In Python, a memory-efficient structure is not always faster.

### Task 7
- Avoid repeated string concatenation.
- Baseline: `s += 'x'` creates a new string each time; optimized: builds a list, then `''.join()`.
- Strings are immutable in Python, so concatenation creates multiple temporary objects.
- Using `join` avoids this overhead and is more efficient.

### Task 8
- Use better algorithms, not just better code.
- Linear search (checks each element) vs. Binary search (halves search space each step).
- Binary search is much faster for sorted data, reducing comparisons from linear to logarithmic.
- Algorithm choice has a bigger impact on performance than code tweaks.

### Task 9
- Loop runs 2 million iterations and computes a sum.
- Baseline: converts `i` to int each time, even though `i` is already an int.
- `int(i)` calls a function, checks type, and returns the same value, adding unnecessary overhead.
- Optimized: removes redundant conversion, directly uses the integer value.
- Performance nearly doubles by eliminating unnecessary function calls.
- Both versions are O(N), but the optimized version is faster due to less overhead.

### Task 10
- Take a list of 2 million numbers and create a new list where each value is doubled.
- Baseline: iterates and appends each processed value to a new list.
- Optimized: uses list comprehensions, which are more compact and efficient in Python.
- List comprehensions use a low-level loop in C, reducing interpreter overhead.
- Main advantages: no repeated `append()` calls, fewer bytecode instructions, more efficient memory allocation.
- Both are O(N), but list comprehensions are faster due to lower constant factors.

### Task 11
- Method checks all possible pairs of elements to find duplicates.
- Baseline: O(N²) time, O(1) space (no extra memory), inefficient due to repeated comparisons.
- Optimized: uses a set to store seen values, allowing instant detection of duplicates.
- Set provides constant-time lookups due to hashing.
- Optimized: O(N) time, O(N) space (extra memory for set).
- Trade-off: baseline uses less memory but is slow; optimized uses more memory but is much faster.
- Optimized version is better as it avoids redundant comparisons.

---

## General Notes
- Eliminating unnecessary operations inside tight loops is critical for performance.
- Algorithm choice and memory access patterns can have a bigger impact than micro-optimizations.
- In Python, readability and simplicity often outweigh low-level optimizations that work in other languages.
