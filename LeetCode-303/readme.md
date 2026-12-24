# LeetCode 303 — Range Sum Query - Immutable

## Problem Information

| Information | Details |
|---|---|
| Problem Number | 303 |
| Problem Name | Range Sum Query - Immutable |
| Difficulty | Easy |
| Language | Python |
| Topic | Array |
| Pattern | Prefix Sum / Precomputation |
| Additional Concept | Classes and Objects |
| Status | Accepted |
| Date Solved | December 24, 2026 |

**Problem Link:** [Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/)

---

## Problem Statement

Given an integer array `nums`, calculate the sum of elements between two given indices `left` and `right`, including both endpoints.

Implement the `NumArray` class:

- `NumArray(nums)` initializes the object with the given array.
- `sumRange(left, right)` returns the sum of elements between the given indices.

The array remains unchanged throughout all the queries.

## Example

```python
nums = [-2,0,3,-5,2,-1]

obj = NumArray(nums)

obj.sumRange(0,2)
obj.sumRange(2,5)
obj.sumRange(0,5)
```

**Output:**

```text
1
-1
-3
```

### Explanation

```text
sumRange(0,2) = -2 + 0 + 3 = 1

sumRange(2,5) = 3 - 5 + 2 - 1 = -1

sumRange(0,5) = -2 + 0 + 3 - 5 + 2 - 1 = -3
```

## Constraints

- `1 <= nums.length <= 10⁴`
- `-10⁵ <= nums[i] <= 10⁵`
- `0 <= left <= right < nums.length`
- At most `10⁴` calls will be made to `sumRange()`.

---

## My Initial Approach

Initially, I planned to calculate the sum of elements between the given indices using a for loop.

Since I was not comfortable with classes and objects in Python, I required guidance to understand the purpose of `__init__()` and `self`.

After understanding how to store the array inside an object, I implemented the range sum logic using a simple for loop.

### Original Implementation

```python
class NumArray:

    def __init__(self, nums: list[int]):
        # Write your initialization logic here
        self.nums = nums
        pass

    def sumRange(self, left: int, right: int) -> int:
        # Write your range sum logic here
        sum = 0
        for i in range(left,right+1):
            sum += nums[i]
        return sum
        pass


nums = [-2, 0, 3, -5, 2, -1]

obj = NumArray(nums)

print(obj.sumRange(0, 2))
print(obj.sumRange(2, 5))
print(obj.sumRange(0, 5))
```

### Mistake in My Initial Implementation

Although I stored the array using `self.nums`, I accessed it using `nums` inside the `sumRange()` method.

This worked in my local environment because a global variable named `nums` was available.

However, it would not correctly access the array belonging to a different object.

### Failing Test Case

```python
obj = NumArray([1,2,3])
print(obj.sumRange(0,2))
```

```text
Expected Output: 6
Actual Output:   1
```

The method was accessing the global array instead of the array stored inside the object.

### Correction

```python
# Incorrect
sum += nums[i]

# Correct
sum += self.nums[i]
```

---

## Approach 1 — Direct Array Traversal

After correcting the array reference, I submitted my initial approach.

### Python Solution

```python
class NumArray:

    def __init__(self, nums: list[int]):
        self.nums = nums

    def sumRange(self, left: int, right: int) -> int:
        sum = 0

        for i in range(left, right + 1):
            sum += self.nums[i]

        return sum
```

### Variables Used

| Variable | Purpose |
|---|---|
| `self.nums` | Stores the original array inside the object |
| `left` | Starting index |
| `right` | Ending index |
| `sum` | Stores the range sum |
| `i` | Current index |

### Algorithm

1. Store the array inside the object.
2. Initialize the sum as zero for every query.
3. Traverse from `left` to `right`.
4. Add each element to the sum.
5. Return the calculated sum.

### Dry Run

```python
nums = [-2,0,3,-5,2,-1]
left = 2
right = 5
```

| Index | Element | Running Sum |
|---:|---:|---:|
| 2 | 3 | 3 |
| 3 | -5 | -2 |
| 4 | 2 | 0 |
| 5 | -1 | -1 |

**Output:** `-1`

### Complexity Analysis

| Operation | Complexity |
|---|---|
| Initialization | O(1) |
| Each Query | O(n) — Worst Case |
| Auxiliary Space | O(1) |
| Q Queries | O(Q × n) — Worst Case |

### Initial Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 15/15 |
| Runtime | 2550 ms |
| Runtime Beats | 12.40% |
| Memory Usage | 22.51 MB |
| Memory Beats | 54.71% |

### Limitation of This Approach

Although the solution passed all the test cases, the runtime was very high.

Every time `sumRange()` was called, the elements within the given range were traversed again.

Since the array does not change, these repeated calculations can be avoided by calculating the prefix sums beforehand.

---

## Approach 2 — Optimized Prefix Sum

After completing the initial submission, I learned how to optimize the range sum queries using prefix sums.

The main idea is to calculate and store all the running sums during object initialization.

Instead of traversing the array for every query, the required sum can be calculated by subtracting two prefix sum values.

### Optimized Python Solution

```python
class NumArray:

    def __init__(self, nums: list[int]):
        self.prefix = [0]
        total = 0

        for i in range(len(nums)):
            total += nums[i]
            self.prefix.append(total)

    def sumRange(self, left: int, right: int) -> int:
        return self.prefix[right + 1] - self.prefix[left]
```

### Variables Used

| Variable | Purpose |
|---|---|
| `nums` | Original input array |
| `self.prefix` | Stores the prefix sums inside the object |
| `total` | Maintains the running sum during initialization |
| `i` | Current array index |
| `left` | Starting index of the query |
| `right` | Ending index of the query |

---

## Understanding Classes and Objects

### `__init__()`

The `__init__()` method automatically executes when an object is created.

```python
obj = NumArray([-2,0,3,-5,2,-1])
```

In this problem, the prefix sum array is calculated inside `__init__()` so that the calculation happens only once.

### `self`

The `self` keyword refers to the current object.

```python
self.prefix = [0]
```

This stores the prefix sum array inside the object and allows other methods to access it.

### `sumRange()`

This method uses the previously stored prefix sum array to calculate the required range sum.

It can be called multiple times without recalculating the prefix sums.

---

## Algorithm

### Initialization

1. Initialize `self.prefix` with `[0]`.
2. Initialize `total = 0`.
3. Traverse the input array.
4. Add each element to `total`.
5. Append the running sum to `self.prefix`.

### Range Sum Query

1. Access the prefix sum at `right + 1`.
2. Access the prefix sum at `left`.
3. Subtract both values.
4. Return the result.

```text
Range Sum = Prefix[right + 1] - Prefix[left]
```

---

## Dry Run — Optimized Approach

### Input

```python
nums = [-2,0,3,-5,2,-1]
```

### Initial Values

```text
prefix = [0]
total = 0
```

### Prefix Sum Generation

| Index | Element | Running Sum | Prefix Array |
|---:|---:|---:|---|
| Initial | — | 0 | [0] |
| 0 | -2 | -2 | [0,-2] |
| 1 | 0 | -2 | [0,-2,-2] |
| 2 | 3 | 1 | [0,-2,-2,1] |
| 3 | -5 | -4 | [0,-2,-2,1,-4] |
| 4 | 2 | -2 | [0,-2,-2,1,-4,-2] |
| 5 | -1 | -3 | [0,-2,-2,1,-4,-2,-3] |

### Final Prefix Array

```text
Original Array:

Index:      0   1   2   3   4   5
Elements:  -2   0   3  -5   2  -1

Prefix Array:

Index:      0   1   2   3   4   5   6
Prefix:     0  -2  -2   1  -4  -2  -3
```

### Query 1 — sumRange(0,2)

```text
prefix[right + 1] - prefix[left]

= prefix[3] - prefix[0]
= 1 - 0
= 1
```

### Query 2 — sumRange(2,5)

```text
prefix[right + 1] - prefix[left]

= prefix[6] - prefix[2]
= -3 - (-2)
= -1
```

### Query 3 — sumRange(0,5)

```text
prefix[right + 1] - prefix[left]

= prefix[6] - prefix[0]
= -3 - 0
= -3
```

### Final Output

```text
1
-1
-3
```

---

## Why Do We Initialize the Prefix Array With Zero?

The additional zero represents the sum before the first element.

```python
self.prefix = [0]
```

Without this additional zero, a separate condition would be required whenever the left index is zero.

By including zero, the same formula can be used for every valid query.

```python
self.prefix[right + 1] - self.prefix[left]
```

It also means that `prefix[k]` contains the sum of the first `k` elements of the original array.

---

## Why This Solution Works

The prefix sum at index `right + 1` contains the sum of all elements from index `0` to `right`.

The prefix sum at index `left` contains the sum of all elements before the required range.

Subtracting the second value from the first removes the unwanted elements.

```text
Prefix[right + 1] = Sum of elements from 0 to right

Prefix[left]      = Sum of elements before left

Difference        = Sum of elements from left to right
```

Since the array is immutable, the stored prefix sums can be reused for every query without updating them.

---

## Complexity Analysis

### Time Complexity

**Initialization — O(n)**

The original array is traversed once to generate the prefix sum array.

**Each Query — O(1)**

Only two array accesses and one subtraction are required.

For `Q` queries:

```text
Total Time Complexity = O(n + Q)
```

### Space Complexity — O(n)

An additional prefix sum array containing `n + 1` elements is created.

**Overall Auxiliary Space Complexity: O(n)**

---

## Approach Comparison

| Operation | Direct Traversal | Prefix Sum |
|---|---|---|
| Initialization | O(1) | O(n) |
| Each Query | O(n) worst case | O(1) |
| Auxiliary Space | O(1) | O(n) |
| Q Queries | O(Q × n) worst case | O(n + Q) |
| Repeated Calculations | Yes | No |
| Suitable for Multiple Queries | Less efficient | Efficient |

The optimized approach uses additional memory to reduce the time required for each query.

This is an example of a time-space trade-off.

---

## Edge Cases

| Array | Query | Expected Output |
|---|---|---:|
| `[5]` | (0,0) | 5 |
| `[1,2,3]` | (0,2) | 6 |
| `[-1,-2,-3]` | (0,2) | -6 |
| `[0,0,0]` | (0,2) | 0 |
| `[1,2,3,4]` | (2,2) | 3 |
| `[1,-1,2,-2]` | (0,3) | 0 |
| `[-2,0,3,-5,2,-1]` | (2,5) | -1 |

---

## Final Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 15/15 |
| Runtime | 8 ms |
| Runtime Beats | 77.67% |
| Memory Usage | 22.64 MB |
| Memory Beats | 32.92% |
| Initialization | O(n) |
| Query Complexity | O(1) |
| Auxiliary Space | O(n) |
| Submitted On | December 24, 2026 |

## Performance Improvement

| Metric | Initial Solution | Optimized Solution |
|---|---:|---:|
| Runtime | 2550 ms | 8 ms |
| Runtime Beats | 12.40% | 77.67% |
| Memory Usage | 22.51 MB | 22.64 MB |
| Test Cases | 15/15 | 15/15 |

### Runtime Reduction

```text
2550 - 8 = 2542 ms

Runtime Reduction = (2542 / 2550) × 100
                  ≈ 99.69%
```

### Runtime Comparison

```text
Direct Traversal : 2550 ms
Prefix Sum       :    8 ms

2550 / 8 = 318.75
```

The optimized submission recorded approximately 319 times faster execution with only 0.13 MB of additional memory.

These values are based on the recorded submissions, and actual runtime may vary between executions.

---

## Mistakes I Made

| Mistake | Correction |
|---|---|
| Lack of understanding of `__init__()` | Learned how object initialization works |
| Accessed the global `nums` variable | Used `self.nums` |
| Recalculated the sum for every query | Used prefix sum precomputation |
| Used unnecessary `pass` statements | Removed them |
| Used `sum` as a variable name | Used `total` in the optimized approach to avoid shadowing the built-in function |

## Concepts Practised

- Array traversal
- Range sum queries
- Running sum
- Prefix sum
- Precomputation
- Classes and objects
- Object initialization
- Instance variables
- Time-space trade-off
- Algorithm optimization

## Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| 1480. Running Sum of 1D Array | Easy | Running Sum |
| 1732. Find the Highest Altitude | Easy | Prefix Sum |
| 2574. Left and Right Sum Differences | Easy | Left and Right Sum |
| 724. Find Pivot Index | Easy | Running Sum |
| 1991. Find the Middle Index in Array | Easy | Running Sum |
| 1413. Minimum Value to Get Positive Step by Step Sum | Easy | Minimum Running Sum |
| 1588. Sum of All Odd Length Subarrays | Easy | Subarray Sum |

---

## Problem-Solving Attribution

| Contribution | Attribution |
|---|---|
| Understanding Classes and Objects | Guided learning |
| Understanding `__init__()` and `self` | Guided |
| Storing the Input Array | Independently identified after explanation |
| Direct Range Sum Logic | Independently implemented |
| Correcting the Array Reference | Assisted |
| Initial Accepted Solution | Self-developed logic with guided corrections |
| Prefix Sum Optimization | Solution-assisted |
| Optimized Implementation | Provided solution |
| Independent Optimized Reattempt | Pending |

I independently implemented the direct range sum calculation after receiving guidance on classes and objects.

My initial solution required a correction in accessing the array stored inside the object.

After submitting the initial approach, I understood that repeatedly traversing the array was inefficient.

I required assistance to understand and implement the optimized prefix sum approach.

**Initial Approach Attribution:** Self-developed logic with guided corrections.

**Optimized Approach Attribution:** Solution-assisted.

---

## My Problem-Solving Experience

I initially struggled with this problem because I was not comfortable with classes and objects in Python.

After understanding how `__init__()` and `self` work, I was able to implement the direct range sum calculation.

Although my initial submission passed all the test cases, the runtime was 2550 ms, which showed that my approach was inefficient.

I then learned how prefix sum precomputation can avoid repeated calculations.

The optimized solution reduced the recorded runtime to 8 ms while requiring only a small increase in memory usage.

This problem helped me understand why selecting an efficient approach is important even when the initial solution is accepted.

## Key Learnings

- `__init__()` executes when an object is created.
- Instance variables can be accessed using `self`.
- Prefix sums can be calculated once and reused multiple times.
- Range sums can be calculated using subtraction.
- Adding an initial zero simplifies prefix sum indexing.
- Additional memory can be used to reduce computation time.
- Passing all test cases does not necessarily mean that the solution is optimized.

## Personal Takeaway

I realised that my understanding of classes and objects needs improvement.

Although I was familiar with running sums, I struggled to apply the concept within a class-based problem.

I need to practise Python object-oriented programming alongside DSA so that unfamiliar syntax does not prevent me from implementing an approach that I already understand.

I also need to independently reattempt the prefix sum optimization to make sure I can apply it to other range sum problems.

## Conclusion

I successfully completed the Range Sum Query - Immutable problem using two different approaches.

The initial approach used direct array traversal with O(n) query complexity and O(1) auxiliary space.

The optimized approach used prefix sum precomputation to reduce each query to O(1) time with O(n) auxiliary space.

This problem helped me improve my understanding of prefix sums, precomputation, classes and objects, and the importance of algorithm optimization.