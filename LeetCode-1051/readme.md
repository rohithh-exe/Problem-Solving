# LeetCode 1051 — Height Checker

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 1051 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Sorting, Counting |
| Approach | Sorting and Index-Based Comparison |
| Status | Accepted |
| Date Solved | December 18, 2026 |
| Problem Link | [Height Checker](https://leetcode.com/problems/height-checker/) |

## Problem Statement

A school wants its students to stand in a single line in non-decreasing order according to their heights.

The current arrangement of students is represented by an integer array `heights`.

The expected arrangement is obtained by sorting the heights in non-decreasing order.

Return the number of indices where the current height differs from the expected height.

## Examples

### Example 1

```python
Input: heights = [1,1,4,2,1,3]
Output: 3
```

Explanation:

```text
Current:  [1,1,4,2,1,3]
Expected: [1,1,1,2,3,4]
               ^   ^ ^
```

The values at indices 2, 4 and 5 differ.

Therefore, the result is 3.

### Example 2

```python
Input: heights = [5,1,2,3,4]
Output: 5
```

All five positions differ from their expected positions.

### Example 3

```python
Input: heights = [1,2,3,4,5]
Output: 0
```

The array is already sorted, so no positions differ.

## Constraints

- `1 <= heights.length <= 100`
- `1 <= heights[i] <= 100`

---

## Approach — Sorting and Index-Based Comparison

### Understanding the Logic

The problem does not require calculating the minimum number of swaps needed to arrange the students.

Instead, it requires comparing the current arrangement with the expected sorted arrangement and counting the mismatched positions.

The original array must remain available for comparison.

Therefore, the solution creates a sorted copy using Python's `sorted()` function.

```python
expected = sorted(heights)
```

A counter is initialized to track the number of mismatched positions.

```python
count = 0
```

Both arrays are then compared index by index.

```python
for i in range(len(heights)):
    if heights[i] != expected[i]:
        count += 1
```

Whenever the current height differs from the expected height, the counter increases by one.

After completing the traversal, the counter contains the required result.

## Variables Used

| Variable | Purpose |
|---|---|
| `heights` | Original arrangement of students |
| `expected` | Sorted arrangement of students |
| `count` | Number of mismatched positions |
| `i` | Current comparison index |

## Algorithm

1. Create a sorted copy of `heights`.
2. Initialize `count = 0`.
3. Traverse the original array using its indices.
4. Compare each element with the corresponding element in the sorted array.
5. If the elements differ, increment `count`.
6. If the elements are equal, continue without modifying the counter.
7. Return `count` after completing the traversal.

## Python Solution

```python
class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        expected = sorted(heights)
        count = 0

        for i in range(len(heights)):
            if heights[i] != expected[i]:
                count += 1

        return count
```

---

## Complete Step-by-Step Dry Run

### Input

```python
heights = [1,1,4,2,1,3]
```

### Step 1 — Create the Expected Arrangement

Execute:

```python
expected = sorted(heights)
```

Result:

```python
heights  = [1,1,4,2,1,3]
expected = [1,1,1,2,3,4]
```

The original array remains unchanged because `sorted()` returns a new list.

### Step 2 — Initialize the Counter

```python
count = 0
```

### Step 3 — Begin Traversal

```python
for i in range(len(heights)):
```

Since the array contains six elements:

```python
range(len(heights)) = range(6)
```

The loop processes indices 0 through 5.

### Iteration 1

**Current state:**

```python
i = 0
count = 0
```

Evaluate the condition:

```text
heights[i] != expected[i]

heights[0] != expected[0]

1 != 1

False
```

Both heights are equal.

The `if` block is skipped.

```python
count = 0
```

---

### Iteration 2

**Current state:**

```python
i = 1
count = 0
```

Evaluate the condition:

```text
heights[i] != expected[i]

heights[1] != expected[1]

1 != 1

False
```

Both heights are equal.

No counter increment occurs.

```python
count = 0
```

---

### Iteration 3

**Current state:**

```python
i = 2
count = 0
```

Evaluate the condition:

```text
heights[i] != expected[i]

heights[2] != expected[2]

4 != 1

True
```

The current height differs from the expected height.

Execute:

```python
count += 1
```

Counter update:

```text
count = 0 + 1
count = 1
```

The first mismatched position has been identified.

---

### Iteration 4

**Current state:**

```python
i = 3
count = 1
```

Evaluate the condition:

```text
heights[i] != expected[i]

heights[3] != expected[3]

2 != 2

False
```

Both values are equal.

The counter remains unchanged.

```python
count = 1
```

---

### Iteration 5

**Current state:**

```python
i = 4
count = 1
```

Evaluate the condition:

```text
heights[i] != expected[i]

heights[4] != expected[4]

1 != 3

True
```

The current height differs from the expected height.

Execute:

```python
count += 1
```

Counter update:

```text
count = 1 + 1
count = 2
```

The second mismatched position has been identified.

---

### Iteration 6

**Current state:**

```python
i = 5
count = 2
```

Evaluate the condition:

```text
heights[i] != expected[i]

heights[5] != expected[5]

3 != 4

True
```

Execute:

```python
count += 1
```

Counter update:

```text
count = 2 + 1
count = 3
```

The third mismatched position has been identified.

### Loop Termination

All six indices have been processed.

The `for` loop terminates and the function executes:

```python
return count
```

### Final Output

```python
3
```

## Complete Execution Table

| Iteration | `i` | Current Height | Expected Height | Condition | `count` Before | `count` After |
|---:|---:|---:|---:|---|---:|---:|
| 1 | 0 | 1 | 1 | `1 != 1` False | 0 | 0 |
| 2 | 1 | 1 | 1 | `1 != 1` False | 0 | 0 |
| 3 | 2 | 4 | 1 | `4 != 1` True | 0 | 1 |
| 4 | 3 | 2 | 2 | `2 != 2` False | 1 | 1 |
| 5 | 4 | 1 | 3 | `1 != 3` True | 1 | 2 |
| 6 | 5 | 3 | 4 | `3 != 4` True | 2 | 3 |
| End | — | — | — | Return `count` | 3 | 3 |

---

## Visual Representation

```text
Index:       0    1    2    3    4    5

Current:    [1,   1,   4,   2,   1,   3]
             |    |    |    |    |    |
Expected:   [1,   1,   1,   2,   3,   4]

Comparison:  =    =    !=   =    !=   !=

Mismatch:    0    0    1    0    1    1

Count:       0    0    1    1    2    3
```

```text
Total mismatches = 0 + 0 + 1 + 0 + 1 + 1
                 = 3
```

## Why `sorted()` Is Used Instead of `sort()`

Python provides two commonly used sorting methods.

### Using `sorted()`

```python
heights = [1,1,4,2,1,3]
expected = sorted(heights)
```

Result:

```python
heights  = [1,1,4,2,1,3]
expected = [1,1,1,2,3,4]
```

The original array remains unchanged.

### Using `sort()`

```python
heights = [1,1,4,2,1,3]
heights.sort()
```

Result:

```python
heights = [1,1,1,2,3,4]
```

The original arrangement is lost.

Without preserving the original arrangement separately, it would no longer be possible to compare the original and expected positions.

### Comparison

| Feature | `sorted()` | `list.sort()` |
|---|---|---|
| Returns a new list | Yes | No |
| Modifies the original list | No | Yes |
| Return value | Sorted list | None |
| Suitable for this implementation | Yes | Requires a separate original copy |

## Understanding Mismatches Versus Swaps

Consider:

```python
heights = [2,1]
```

Expected arrangement:

```python
[1,2]
```

Only one swap is needed to sort the array.

However, both positions differ from their expected values.

Therefore, the correct result is:

```python
2
```

This demonstrates that the problem counts mismatched positions rather than sorting operations.

---

## Correctness of the Algorithm

### Expected Arrangement

The `sorted()` function produces a non-decreasing arrangement containing the same elements as the original array.

Therefore, `expected` represents the required arrangement of student heights.

### Initialization

Initially, `count = 0` because no positions have been examined.

### Maintaining the Counter

Before each iteration, `count` represents the number of mismatches among all previously processed positions.

If:

```python
heights[i] != expected[i]
```

the current position is a mismatch, so the counter increases by one.

Otherwise, both values are equal and the counter remains unchanged.

This ensures that every mismatched position is counted exactly once.

### Termination

After processing all indices, `count` contains the total number of positions where the original and expected heights differ.

Therefore, returning `count` produces the required result.

---

## Additional Dry Run — All Positions Differ

### Input

```python
heights = [5,1,2,3,4]
```

### Sorted Arrangement

```python
expected = [1,2,3,4,5]
```

| `i` | Current | Expected | Condition | `count` After |
|---:|---:|---:|---|---:|
| 0 | 5 | 1 | True | 1 |
| 1 | 1 | 2 | True | 2 |
| 2 | 2 | 3 | True | 3 |
| 3 | 3 | 4 | True | 4 |
| 4 | 4 | 5 | True | 5 |

Final output:

```python
5
```

## Additional Dry Run — Already Sorted Array

### Input

```python
heights = [1,2,3,4,5]
```

### Sorted Arrangement

```python
expected = [1,2,3,4,5]
```

| `i` | Current | Expected | Condition | `count` After |
|---:|---:|---:|---|---:|
| 0 | 1 | 1 | False | 0 |
| 1 | 2 | 2 | False | 0 |
| 2 | 3 | 3 | False | 0 |
| 3 | 4 | 4 | False | 0 |
| 4 | 5 | 5 | False | 0 |

Final output:

```python
0
```

---

## Complexity Analysis

Let `n` represent the number of elements in `heights`.

### Time Complexity

The sorting operation:

```python
expected = sorted(heights)
```

Requires O(n log n) time in the worst case.

The comparison loop:

```python
for i in range(len(heights)):
```

Requires O(n) time.

Each comparison and counter increment requires constant time.

| Operation | Complexity |
|---|---|
| Creating the sorted arrangement | O(n log n) worst case |
| Counter initialization | O(1) |
| Array traversal | O(n) |
| Element comparison | O(1) per iteration |
| Counter increment | O(1) |
| Returning the result | O(1) |

Combining the operations:

```text
T(n) = O(n log n) + O(n)
     = O(n log n)
```

**Final Time Complexity: O(n log n)**

### Space Complexity

The implementation creates an additional list:

```python
expected = sorted(heights)
```

This list contains `n` elements.

The variables `count` and `i` require constant space.

Python's sorting implementation may also require temporary auxiliary storage.

```text
S(n) = O(n) + O(1)
     = O(n)
```

**Final Auxiliary Space Complexity: O(n)**

### Best, Average and Worst Cases

Python uses an adaptive sorting algorithm called Timsort, which can take advantage of existing ordered sequences.

| Case | Time Complexity | Auxiliary Space |
|---|---|---|
| Best case | O(n) | O(n) |
| Average case | O(n log n) | O(n) |
| Worst case | O(n log n) | O(n) |

The comparison loop always executes `n` iterations.

---

## Edge Cases

| Input | Expected Output | Scenario |
|---|---:|---|
| `[1]` | 0 | Single element |
| `[1,1,1]` | 0 | Identical heights |
| `[1,2,3,4,5]` | 0 | Already sorted |
| `[5,1,2,3,4]` | 5 | All positions differ |
| `[2,1]` | 2 | Minimum unsorted array |
| `[1,1,4,2,1,3]` | 3 | Mixed values and duplicates |
| `[5,4,3,2,1]` | 4 | Reverse order with unchanged middle |
| `[2,1,2,1]` | 2 | Repeated heights |
| `[100,1,100]` | 2 | Maximum and minimum allowed values |
| `[100,100,100]` | 0 | Identical maximum values |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 81/81 |
| Runtime | 1 ms |
| Runtime Beats | 27.04% |
| Memory Usage | 19.14 MB |
| Memory Beats | 53.46% |
| Language | Python 3 |
| Time Complexity | O(n log n) |
| Auxiliary Space Complexity | O(n) |
| Original Array Modified | No |
| Submission Date | December 18, 2026 |
| Submission Time | 9:41 PM |

## Performance Analysis

The submitted solution achieved a runtime of 1 ms and memory usage of 19.14 MB.

The implementation uses Python's built-in sorting function to construct the expected arrangement, followed by a linear comparison.

The sorting operation is the dominant contributor to the overall worst-case time complexity.

Although the solution is straightforward and efficient for the given constraints, a frequency-based approach can achieve better asymptotic complexity by taking advantage of the limited range of heights.

Runtime and memory measurements may vary between submissions. Correctness and theoretical complexity remain the primary measures of algorithmic efficiency.

---

## Possible Optimization — Counting Sort

The problem guarantees that student heights are between 1 and 100.

This limited value range makes frequency-based sorting a possible alternative.

Instead of comparison-based sorting, the frequency of each height can be recorded using a fixed-size counting array.

The expected sorted order can then be generated from these frequencies and compared with the original arrangement.

By generating expected values directly during comparison, a separate sorted list can be avoided.

### Complexity of the Optimized Approach

Let `m` represent the range of possible height values.

```text
Time complexity: O(n + m)
Auxiliary space: O(m)
```

Since `m = 100` is fixed by the problem constraints:

```text
Time complexity: O(n)
Auxiliary space: O(1)
```

This optimization has not been implemented or submitted yet and remains a topic for future practice.

## Comparison of Possible Approaches

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Bubble sort and comparison | O(n²) | O(n) when preserving the original array |
| Built-in sorting and comparison | O(n log n) | O(n) |
| Frequency counting with direct comparison | O(n + m) | O(m) |
| Frequency counting under fixed constraints | O(n) | O(1) |

The submitted approach prioritizes simplicity, while the counting-based approach provides an opportunity to explore further optimization.

---

## Comparison With Previously Solved Problems

| Problem | Main Concept |
|---|---|
| #1365 — How Many Numbers Are Smaller Than the Current Number | Array comparisons and counting |
| #2974 — Minimum Number Game | Sorting and array manipulation |
| #1460 — Make Two Arrays Equal by Reversing Subarrays | Comparing element frequencies |
| #242 — Valid Anagram | Frequency comparison |
| #75 — Sort Colors | In-place sorting and partitioning |
| #905 — Sort Array By Parity | Conditional partitioning |
| #1051 — Height Checker | Sorting and index-based comparison |

Unlike Sort Colors, this problem does not require modifying the original array.

Preserving the original arrangement is important because the solution depends on comparing corresponding positions before and after sorting.

## Concepts Used

### Sorting

```python
expected = sorted(heights)
```

Creating the expected non-decreasing arrangement.

### Array Traversal

```python
for i in range(len(heights)):
```

Accessing each position of the original and expected arrays.

### Element Comparison

```python
heights[i] != expected[i]
```

Determining whether the current position differs from the expected position.

### Conditional Counting

```python
count += 1
```

Incrementing the counter only when a mismatch is identified.

### Preserving Original Data

Using a sorted copy rather than modifying the original array.

### Constraint-Based Optimization

Recognizing that a limited range of input values may allow a frequency-based sorting approach.

---

## Mistakes and Observations

I referred to the complete solution for this problem rather than developing the implementation independently.

There were no unsuccessful submissions recorded for this implementation.

The important observations from reviewing the solution are:

- The problem counts mismatched positions, not the number of swaps required.
- The original arrangement must be preserved for comparison.
- `sorted()` returns a new list, whereas `sort()` modifies the existing list.
- Repeated heights must be compared by position rather than by membership.
- Sorting contributes O(n log n) worst-case time complexity.
- The additional sorted list requires O(n) auxiliary space.
- The limited range of heights creates an opportunity for counting-based optimization.

## Key Learnings

- Comparing an original array with its sorted arrangement.
- Understanding the difference between `sorted()` and `sort()`.
- Preserving original input when required for comparison.
- Counting mismatched positions using conditional statements.
- Understanding the difference between mismatches and sorting operations.
- Analyzing sorting and traversal complexities together.
- Recognizing the memory requirements of creating an additional list.
- Understanding how problem constraints influence algorithm selection.
- Identifying opportunities for counting sort.
- Recognizing the difference between an accepted solution and independent mastery.

## Personal Takeaway

I completed this problem by referring to a sorting and comparison-based solution.

The approach helped reinforce the importance of preserving original data when comparing an array against its expected arrangement.

It also demonstrated that not every array problem requires in-place modification. Sometimes, maintaining a separate copy is necessary for a straightforward implementation.

Although the solution was accepted, I have not independently mastered this problem yet.

I plan to revisit it without referring to the existing implementation and explore the counting-based optimization to strengthen my understanding of sorting and frequency counting.

## Conclusion

I completed Height Checker using a sorting and index-based comparison approach.

The solution creates a sorted copy of the original array, compares corresponding elements and counts the mismatched positions.

- **Time Complexity:** O(n log n)
- **Auxiliary Space Complexity:** O(n)
- **Test Cases Passed:** 81/81
- **Submission Status:** Accepted

This problem reinforced sorting fundamentals, array comparison, conditional counting, data preservation and complexity analysis.

Independent revision and counting sort optimization are planned.