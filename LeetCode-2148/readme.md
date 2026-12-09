# LeetCode 2148 — Count Elements With Strictly Smaller and Greater Elements

**Difficulty:** Easy  
**Topics:** Array, Sorting, Counting, Maximum and Minimum Tracking  
**Language:** Python 3  
**Status:** Accepted  
**Problem Link:** [LeetCode #2148](https://leetcode.com/problems/count-elements-with-strictly-smaller-and-greater-elements/)

---

## Problem Description

Given an integer array `nums`, return the number of elements that have both a strictly smaller element and a strictly greater element appearing somewhere in the array.

An element qualifies only when:

- At least one element in the array is smaller than it.
- At least one element in the array is greater than it.

Duplicate elements are allowed, and each qualifying occurrence must be counted separately.

### Example 1

**Input:**

```python
nums = [11, 7, 2, 15]
```

**Output:**

```text
2
```

**Explanation:**

- `11` has smaller elements `7` and `2`, and a greater element `15`.
- `7` has a smaller element `2` and greater elements `11` and `15`.
- `2` is the minimum element.
- `15` is the maximum element.

Therefore, two elements satisfy the required condition.

### Example 2

**Input:**

```python
nums = [-3, 3, 3, 90]
```

**Output:**

```text
2
```

**Explanation:**

Both occurrences of `3` have a strictly smaller element `-3` and a strictly greater element `90`.

Since duplicate occurrences are counted individually, the answer is `2`.

### Constraints

- `1 <= nums.length <= 100`
- `-10^5 <= nums[i] <= 10^5`

---

## Approach — Maximum and Minimum Tracking

### Initial Idea

Instead of comparing every element against every other element, the problem can be simplified by finding the global minimum and maximum values.

Any element that is different from both the minimum and maximum must have at least one smaller and one greater element in the array.

Therefore, the required condition can be reduced to:

```python
nums[i] != minimum and nums[i] != maximum
```

This avoids nested loops and unnecessary sorting.

The approach builds upon the maximum and minimum tracking technique used in LeetCode #2733 — Neither Minimum nor Maximum.

However, there is an important difference between the two problems:

| Feature | LeetCode #2733 | LeetCode #2148 |
|---|---|---|
| Objective | Return any qualifying element | Count all qualifying elements |
| Duplicate elements | Not allowed | Allowed |
| No qualifying element | Return -1 | Return 0 |
| Constant-time three-element approach | Applicable | Not sufficient |
| Complete array processing | Not necessary | Required in the worst case |

For this problem, identifying just one qualifying element is insufficient because every qualifying occurrence must be counted.

---

## Algorithm

1. Find the minimum element using `min(nums)`.
2. Find the maximum element using `max(nums)`.
3. Initialize a counter to `0`.
4. Traverse every element in the array.
5. Check whether the current element is different from both the minimum and maximum values.
6. If both conditions are satisfied, increment the counter.
7. Return the final count.

---

## Python Solution — Original Accepted Implementation

```python
class Solution:
    def countElements(self, nums: list[int]) -> int:
        minimum = min(nums)
        maximum = max(nums)
        count = 0
        for i in range(len(nums)):
            if nums[i] != minimum and nums[i] != maximum:
                count += 1
        return count
```

**Submission Status: Accepted — 127 / 127 test cases passed**

---

## Step-by-Step Explanation

### Step 1 — Find the Minimum Element

```python
minimum = min(nums)
```

The built-in `min()` function returns the smallest element in the array.

For example:

```python
nums = [11, 7, 2, 15]
minimum = min(nums)
```

Result:

```text
minimum = 2
```

The minimum element cannot satisfy the problem's condition because no element in the array is strictly smaller than it.

### Step 2 — Find the Maximum Element

```python
maximum = max(nums)
```

The built-in `max()` function returns the largest element in the array.

Result:

```text
maximum = 15
```

The maximum element cannot satisfy the condition because no element in the array is strictly greater than it.

### Step 3 — Initialize the Counter

```python
count = 0
```

The counter stores the total number of qualifying elements encountered during traversal.

Initializing it to zero also ensures that the correct answer is returned when no qualifying elements exist.

### Step 4 — Traverse the Array

```python
for i in range(len(nums)):
```

The loop visits every valid index in the array.

For an array containing four elements:

```python
range(len(nums))
```

Generates the indices:

```text
0, 1, 2, 3
```

### Step 5 — Check Both Conditions

```python
if nums[i] != minimum and nums[i] != maximum:
```

The condition verifies that the current element is:

- Not equal to the global minimum.
- Not equal to the global maximum.

The logical `and` operator requires both conditions to be true.

Since every array element lies between the global minimum and maximum, excluding both extremes guarantees that the current element has a strictly smaller and a strictly greater element.

### Step 6 — Increment the Counter

```python
count += 1
```

Whenever the current element satisfies both conditions, the counter increases by one.

Duplicate qualifying elements are counted separately because every index is processed individually.

### Step 7 — Return the Result

```python
return count
```

After all elements have been examined, the counter represents the total number of qualifying occurrences.

---

## Dry Run — Example 1

**Input:**

```python
nums = [11, 7, 2, 15]
```

### Initialization

```text
minimum = 2
maximum = 15
count = 0
```

### Iteration Table

| Index | Current Element | Not Minimum? | Not Maximum? | Qualifies? | Count |
|---:|---:|---|---|---|---:|
| 0 | 11 | True | True | Yes | 1 |
| 1 | 7 | True | True | Yes | 2 |
| 2 | 2 | False | True | No | 2 |
| 3 | 15 | True | False | No | 2 |

### Iteration 1

```python
nums[0] = 11
```

Condition:

```python
11 != 2 and 11 != 15
```

Both conditions are true.

```text
count = 1
```

### Iteration 2

```python
nums[1] = 7
```

Condition:

```python
7 != 2 and 7 != 15
```

Both conditions are true.

```text
count = 2
```

### Iteration 3

```python
nums[2] = 2
```

The current element is the minimum.

The condition fails, so the count remains unchanged.

```text
count = 2
```

### Iteration 4

```python
nums[3] = 15
```

The current element is the maximum.

The condition fails, so the count remains unchanged.

```text
count = 2
```

### Final Output

```text
2
```

---

## Dry Run — Duplicate Elements

**Input:**

```python
nums = [-3, 3, 3, 90]
```

### Initialization

```text
minimum = -3
maximum = 90
count = 0
```

| Index | Element | Not Minimum? | Not Maximum? | Count |
|---:|---:|---|---|---:|
| 0 | -3 | False | True | 0 |
| 1 | 3 | True | True | 1 |
| 2 | 3 | True | True | 2 |
| 3 | 90 | True | False | 2 |

### Final Output

```text
2
```

Although the value `3` appears twice, both occurrences are counted because they independently satisfy the required condition.

No set or duplicate-removal operation is necessary.

---

## Debugging Experience

### Mistake — Hardcoded Input Inside the Function

During local development, I used a predefined array to test the algorithm:

```python
nums = [11, 7, 2, 15]
```

This is appropriate when testing a standalone Python script.

However, while copying the implementation from VS Code into LeetCode, I accidentally retained this test array inside the function.

### Incorrect Implementation

```python
class Solution:
    def countElements(self, nums: list[int]) -> int:
        nums = [11, 7, 2, 15]
        minimum = min(nums)
        maximum = max(nums)
        count = 0
        for i in range(len(nums)):
            if nums[i] != minimum and nums[i] != maximum:
                count += 1
        return count
```

The assignment:

```python
nums = [11, 7, 2, 15]
```

overwrites the input argument supplied by LeetCode.

As a result, the function processes the same hardcoded array regardless of the actual test case.

### Why the Sample Test Cases Passed

The first sample input was:

```python
[11, 7, 2, 15]
```

Its expected output was `2`.

The second sample input was:

```python
[-3, 3, 3, 90]
```

Its expected output was also `2`.

Because the hardcoded array always produced `2`, both sample test cases passed despite the implementation error.

This demonstrates that passing sample test cases does not necessarily prove an algorithm is correctly implemented.

### Failing Test Case

**Input:**

```python
nums = [5, 5, 5]
```

**Expected Output:**

```text
0
```

**Actual Output from the Incorrect Function:**

```text
2
```

### Root Cause

The problem was not the minimum and maximum tracking logic.

The function was ignoring its actual input because the parameter `nums` was reassigned to a fixed test array.

### Correction

Remove the hardcoded assignment:

```python
nums = [11, 7, 2, 15]
```

The function then processes the actual array passed by LeetCode.

For the corrected implementation:

```text
minimum = 5
maximum = 5
count = 0
```

Since every element equals both the minimum and maximum, no element qualifies.

**Correct Output:**

```text
0
```

### Lessons Learned

- Avoid hardcoding test inputs inside submission functions.
- Understand the difference between local scripts and function-based coding platforms.
- Always use the input parameters supplied by the platform.
- Test inputs that produce different expected outputs.
- Passing sample test cases is not sufficient proof of correctness.
- Separate algorithmic errors from implementation oversights.

---

## Proof of Correctness

Let:

```text
m = minimum element of nums
M = maximum element of nums
```

Consider an arbitrary element `x` in the array.

### Case 1 — x Is the Minimum

If:

```text
x = m
```

then no array element is strictly smaller than `x`.

Therefore, `x` does not qualify.

### Case 2 — x Is the Maximum

If:

```text
x = M
```

then no array element is strictly greater than `x`.

Therefore, `x` does not qualify.

### Case 3 — x Is Neither the Minimum Nor the Maximum

Every element belongs to the interval between the minimum and maximum.

If `x` differs from both extremes, then:

```text
m < x < M
```

Consequently:

- The minimum element provides a strictly smaller element.
- The maximum element provides a strictly greater element.

Therefore, `x` satisfies both conditions.

The algorithm examines every element and increments the counter exactly when that element satisfies Case 3.

Each qualifying occurrence is counted once, including duplicates.

Thus, the returned count is correct for every valid input.

---

## Complexity Analysis

Let `n` represent the number of elements in the input array.

### Time Complexity — O(n)

The algorithm performs three main operations.

#### 1. Finding the Minimum

```python
minimum = min(nums)
```

The `min()` function examines the elements of the array to identify the smallest value.

**Complexity: O(n)**

#### 2. Finding the Maximum

```python
maximum = max(nums)
```

The `max()` function examines the elements to identify the largest value.

**Complexity: O(n)**

#### 3. Counting Qualifying Elements

```python
for i in range(len(nums)):
```

The loop visits all `n` elements.

Each iteration performs a constant number of comparisons and potentially increments the counter.

**Complexity: O(n)**

#### Total Time Complexity

```text
T(n) = O(n) + O(n) + O(n)
     = O(3n)
     = O(n)
```

The three traversals are consecutive, not nested.

Constant factors are omitted in asymptotic complexity analysis.

**Final Time Complexity: O(n)**

### Auxiliary Space Complexity — O(1)

The implementation uses a fixed number of variables:

- `minimum`
- `maximum`
- `count`
- Loop index `i`

No additional array, dictionary, set, or other input-sized data structure is created.

The memory required by these variables does not grow with the array length.

**Final Auxiliary Space Complexity: O(1)**

### Why the Complexity Is Optimal

The problem requires counting every qualifying occurrence.

An unexamined element could change the final count or alter the global minimum or maximum.

Therefore, an exact solution must inspect the input elements in the worst case.

This establishes a linear-time lower bound for the general array problem.

The implementation achieves that bound using constant auxiliary space.

---

## Comparison With a Top-Runtime Submission

A displayed LeetCode submission recorded a runtime of `0 ms` using essentially the same algorithm.

### Reference Implementation

```python
class Solution:
    def countElements(self, nums: list[int]) -> int:
        # Approach: an element qualifies if min < x < max.
        smallest = min(nums)
        largest = max(nums)
        count = 0
        for i in range(len(nums)):
            if smallest < nums[i] < largest:
                count += 1

        return count
```

### Main Implementation Difference

My implementation uses two inequality checks combined with the logical `and` operator:

```python
if nums[i] != minimum and nums[i] != maximum:
```

The reference implementation uses a chained comparison:

```python
if smallest < nums[i] < largest:
```

For this problem, both conditions are logically equivalent.

### Understanding Chained Comparisons

Python allows multiple comparisons to be combined naturally.

For example:

```python
minimum < nums[i] < maximum
```

expresses the same logical requirement as:

```python
minimum < nums[i] and nums[i] < maximum
```

An important implementation detail is that a chained comparison evaluates its middle expression only once.

In the original condition:

```python
nums[i] != minimum and nums[i] != maximum
```

the array indexing expression may be evaluated twice when the first comparison succeeds.

The chained comparison avoids that repeated indexing.

However, the actual runtime benefit depends on Python's implementation and execution environment.

### Condition Comparison

Suppose:

```text
minimum = 2
maximum = 15
```

| Element | Original Condition | Chained Comparison |
|---:|---|---|
| 2 | False | False |
| 7 | True | True |
| 11 | True | True |
| 15 | False | False |

Both implementations identify exactly the same qualifying elements.

### Algorithm Comparison

| Feature | My Implementation | Reference Implementation |
|---|---|---|
| Minimum calculation | `min(nums)` | `min(nums)` |
| Maximum calculation | `max(nums)` | `max(nums)` |
| Counting traversal | Index-based loop | Index-based loop |
| Condition | Two inequality checks | Chained comparison |
| Time complexity | O(n) | O(n) |
| Auxiliary space complexity | O(1) | O(1) |
| Handles duplicates | Yes | Yes |
| Handles negative values | Yes | Yes |
| Modifies original array | No | No |
| Recorded runtime | 2 ms | 0 ms |

Both implementations achieve the same optimal asymptotic complexity.

The difference in measured runtime does not establish that one algorithm is asymptotically superior.

---

## Understanding Runtime vs. Time Complexity

One important learning outcome from this problem was understanding why two implementations with nearly identical logic can achieve different measured runtimes.

### 1. Constant Factors

Big-O notation describes how execution cost grows with input size.

It does not measure every individual operation performed by the program.

Two O(n) implementations may perform slightly different numbers of indexing operations, comparisons, or instructions.

These differences can affect practical execution time without changing theoretical complexity.

### 2. Timing Precision

A reported runtime of `0 ms` does not mean the program executes instantaneously.

Runtime displays have limited precision, so sufficiently small measured execution times may be reported as zero milliseconds.

### 3. Execution Environment

Measured performance may vary due to factors such as:

- Server workload.
- Hardware and execution environment.
- Python interpreter overhead.
- Runtime measurement precision.
- Other execution-related variability.

Even identical code can produce different runtime measurements across submissions.

### 4. Small Input Constraints

The maximum array length for this problem is only 100.

For such small inputs, minor implementation differences and measurement variability can significantly influence runtime percentiles.

### 5. Algorithm Quality

Runtime percentiles describe the measured performance of a particular submission relative to other submissions.

They do not directly measure:

- Algorithmic correctness.
- Theoretical scalability.
- Code readability.
- Generalization to larger inputs.

The reported `2 ms` and `0 ms` results alone are insufficient to determine exactly why the measured runtimes differed.

Both implementations remain optimal in terms of time and auxiliary space complexity.

---

## Alternative Approaches

### Approach 1 — Brute-Force Comparisons

A straightforward solution could compare each element against the other elements to determine whether a smaller and greater value exist.

This may require nested loops.

**Time Complexity:** O(n²)  
**Auxiliary Space Complexity:** O(1)

### Approach 2 — Sorting

Sorting the entire array allows the smallest and largest values to be identified from the first and last positions.

The remaining qualifying occurrences can then be counted while excluding all occurrences of the extreme values.

However, sorting is unnecessary because the minimum and maximum can be found using linear-time operations.

**Time Complexity:** O(n log n)  
**Auxiliary Space Complexity:** O(n) in the worst case with Python's sorting implementation.

### Approach 3 — Maximum and Minimum Tracking

Find the minimum and maximum values and count all elements different from both.

This avoids sorting and nested comparisons.

**Time Complexity:** O(n)  
**Auxiliary Space Complexity:** O(1)

### Approach Comparison

| Approach | Time Complexity | Auxiliary Space | Assessment |
|---|---|---|---|
| Brute-force comparisons | O(n²) | O(1) | Unnecessary repeated comparisons |
| Full-array sorting | O(n log n) | O(n) | Sorting is unnecessary |
| Minimum and maximum tracking | O(n) | O(1) | Optimal |
| Chained-comparison variation | O(n) | O(1) | Optimal |

---

## Edge Cases

### 1. Single-Element Array

```python
nums = [7]
```

The single element is both the minimum and maximum.

**Output:** `0`

### 2. Two Distinct Elements

```python
nums = [1, 2]
```

Both elements are extreme values.

**Output:** `0`

### 3. All Elements Are Identical

```python
nums = [5, 5, 5]
```

Every element equals both the minimum and maximum.

**Output:** `0`

### 4. Duplicate Qualifying Elements

```python
nums = [1, 2, 2, 3]
```

Both occurrences of `2` qualify.

**Output:** `2`

### 5. Duplicate Minimum and Maximum Values

```python
nums = [1, 1, 2, 3, 3]
```

All occurrences of `1` and `3` are excluded.

Only `2` qualifies.

**Output:** `1`

### 6. Negative Values

```python
nums = [-5, -4, -3, -2, -1]
```

The minimum is `-5`, and the maximum is `-1`.

The qualifying elements are `-4`, `-3`, and `-2`.

**Output:** `3`

### 7. Mixed Positive and Negative Values

```python
nums = [-10, 0, 5, 10]
```

The qualifying elements are `0` and `5`.

**Output:** `2`

### 8. Only Two Distinct Values With Duplicates

```python
nums = [1, 1, 5, 5]
```

Every element is either the minimum or maximum.

**Output:** `0`

---

## Additional Test Cases

| Input | Expected Output |
|---|---:|
| `[11,7,2,15]` | 2 |
| `[-3,3,3,90]` | 2 |
| `[5,5,5]` | 0 |
| `[7]` | 0 |
| `[1,2]` | 0 |
| `[1,2,2,3]` | 2 |
| `[-5,-4,-3,-2,-1]` | 3 |
| `[1,1,2,3,3]` | 1 |
| `[1,1,5,5]` | 0 |
| `[10,20,30,40,50]` | 3 |
| `[50,40,30,20,10]` | 3 |
| `[-100000,0,100000]` | 1 |
| `[0,0,0,1,2,2]` | 1 |
| `[3,2,1,4]` | 2 |

These cases cover duplicate elements, extreme-value repetitions, negative numbers, sorted arrays, reverse-sorted arrays, minimum-length inputs, and boundary values.

---

## LeetCode Submission Results

### Original Accepted Solution

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 127 / 127 |
| Runtime | 2 ms |
| Runtime Beats | 16.13% |
| Memory Usage | 18.09 MB |
| Memory Beats | 100.00% |
| Programming Language | Python 3 |
| Submission Date | December 9, 2026 |
| Submission Time | 12:28 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |

The implementation successfully passed all 127 test cases and recorded a memory performance percentile of 100%.

### Reference Submission Comparison

| Metric | Reference Result |
|---|---|
| Displayed Runtime | 0 ms |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |

The reference submission's memory usage and other submission statistics were not available in the displayed code comparison.

Runtime and memory measurements can vary between executions and should be considered alongside theoretical complexity.

---

## Key Learnings

### Python Fundamentals

- Using the built-in `min()` and `max()` functions.
- Understanding chained comparisons.
- Using logical operators to combine conditions.
- Understanding short-circuit evaluation.
- Distinguishing between local test inputs and function parameters.
- Avoiding accidental reassignment of input parameters.

### Array Problem Solving

- Tracking global minimum and maximum values.
- Recognizing when extreme values can simplify a problem.
- Counting elements that satisfy multiple conditions.
- Handling duplicate elements correctly.
- Handling negative values without additional conditions.
- Processing arrays without modifying the original input.

### Algorithmic Thinking

- Applying previously learned patterns to unfamiliar problems.
- Avoiding unnecessary sorting.
- Eliminating nested comparisons.
- Distinguishing between finding one valid element and counting all valid elements.
- Recognizing when a problem requires complete input traversal.
- Understanding why different comparison expressions can represent the same logic.

### Complexity Analysis

- Analyzing the complexity of Python built-in functions.
- Recognizing that consecutive linear operations remain O(n).
- Understanding constant factors.
- Identifying optimal asymptotic complexity.
- Distinguishing measured runtime from theoretical complexity.
- Evaluating algorithm quality beyond runtime percentiles.

### Debugging and Testing

- Testing inputs with different expected outputs.
- Recognizing false confidence from passing sample cases.
- Identifying input-handling errors.
- Separating logical errors from implementation oversights.
- Reviewing code before transferring it between development environments.

---

## Related Problems

| Problem | Related Concept |
|---|---|
| #2733 — Neither Minimum nor Maximum | Extreme Value Elimination |
| #414 — Third Maximum Number | Maximum Value Selection |
| #1431 — Kids With the Greatest Number of Candies | Maximum Tracking |
| #747 — Largest Number At Least Twice of Others | Maximum and Index Tracking |
| #2239 — Find Closest Number to Zero | Conditional Value Tracking |
| #1365 — How Many Numbers Are Smaller Than the Current Number | Element Comparisons |
| #1913 — Maximum Product Difference Between Two Pairs | Extreme Value Selection |
| #2974 — Minimum Number Game | Minimum Element Selection |

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Pattern:** Extreme Value Exclusion and Conditional Counting  
**Supporting Concepts:** Built-in Functions, Boolean Expressions, Array Traversal, Chained Comparisons  
**Difficulty:** Easy

This problem reinforces the ability to apply an existing algorithmic pattern to a different objective.

While LeetCode #2733 requires finding any qualifying element, LeetCode #2148 requires counting every qualifying occurrence. Understanding this difference is essential when selecting an appropriate algorithm.

---

## Personal Reflection

While solving this problem, I recognized its similarity to LeetCode #2733 — Neither Minimum nor Maximum.

Instead of sorting the entire array or comparing every element against every other element, I identified that finding the global minimum and maximum was sufficient to determine which elements should be counted.

I used Python's built-in `min()` and `max()` functions, followed by a single counting loop.

The algorithm was correct, but I initially made an implementation mistake by accidentally copying a hardcoded test array from my local development environment into the LeetCode function.

Interestingly, both sample test cases had the same expected output, which allowed the incorrect implementation to pass them.

Testing an input with a different expected output exposed the issue and reinforced the importance of testing beyond the provided examples.

After correcting the implementation, the solution passed all 127 test cases with O(n) time and O(1) auxiliary space complexity.

The submission recorded a runtime of 2 ms, while a displayed reference submission using nearly identical logic recorded 0 ms.

Comparing the implementations helped me understand chained comparisons, constant factors, timing precision, and the difference between theoretical algorithm efficiency and measured execution time.

The most important takeaway is that a correct and asymptotically optimal algorithm should not be considered inferior solely because of a lower runtime percentile.

---

## Conclusion

The minimum and maximum tracking approach solves this problem efficiently by eliminating unnecessary sorting and repeated element comparisons.

Every qualifying element is counted exactly once while all occurrences of the minimum and maximum values are excluded.

The implementation achieves optimal linear time complexity and constant auxiliary space.

### Final Results

- **Time Complexity:** O(n)
- **Auxiliary Space Complexity:** O(1)
- **Runtime:** 2 ms
- **Runtime Beats:** 16.13%
- **Memory Usage:** 18.09 MB
- **Memory Beats:** 100.00%
- **Submission Status:** Accepted
- **Test Cases Passed:** 127 / 127

**Algorithmic efficiency should be evaluated through correctness, scalability, and theoretical complexity rather than runtime percentiles alone.**