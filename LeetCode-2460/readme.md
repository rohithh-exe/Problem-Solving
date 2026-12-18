# LeetCode 2460 — Apply Operations to an Array

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 2460 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Simulation, Two Pointers |
| Approach | Two-Pass In-Place Modification |
| Status | Accepted |
| Date Solved | December 17, 2026 |
| Problem Link | [Apply Operations to an Array](https://leetcode.com/problems/apply-operations-to-an-array/) |

## Problem Statement

Given a zero-indexed array `nums` containing non-negative integers, apply operations sequentially from index `0` to `n - 2`.

For each index `i`:

- If `nums[i] == nums[i + 1]`, multiply `nums[i]` by two and set `nums[i + 1]` to zero.
- Otherwise, skip the operation.

After applying all operations, move all zeros to the end of the array while preserving the relative order of the non-zero elements.

Return the resulting array.

The operations must be performed sequentially because each modification may affect the next comparison.

## Examples

### Example 1

```python
Input: nums = [1,2,2,1,1,0]
Output: [1,4,2,0,0,0]
```

Explanation:

```text
Initial array:       [1,2,2,1,1,0]
After operations:   [1,4,0,2,0,0]
After moving zeros: [1,4,2,0,0,0]
```

### Example 2

```python
Input: nums = [0,1]
Output: [1,0]
```

### Example 3

```python
Input: nums = [2,2,2]
Output: [4,2,0]
```

## Constraints

- `2 <= nums.length <= 2000`
- `0 <= nums[i] <= 1000`

---

## Initial Thought Process

After practicing several in-place array manipulation problems, I recognized that this problem could be divided into two independent stages.

The first stage involves comparing adjacent elements and applying the required mathematical operations.

The second stage involves moving all zeros to the end while maintaining the relative order of non-zero elements.

Since I had previously solved Move Zeroes and Sort Array By Parity, I recognized that the second stage could be implemented using an existing pointer-based rearrangement technique.

Instead of creating additional lists, I decided to modify the original array directly using two consecutive loops.

This allowed me to achieve linear time and constant auxiliary space.

I developed the complete approach and implementation independently on my first attempt.

---

## Approach — Two-Pass In-Place Modification

### Phase 1 — Apply Adjacent Element Operations

Traverse the array from index `0` to `len(nums) - 2`.

```python
for i in range(len(nums) - 1):
```

Compare the current element with the next element.

```python
if nums[i] == nums[i + 1]:
```

If both elements are equal, double the current element and replace the next element with zero.

```python
nums[i] = nums[i] * 2
nums[i + 1] = 0
```

The loop stops before the final index because accessing `nums[i + 1]` at the final index would cause an `IndexError`.

### Phase 2 — Move Zeros to the End

Initialize a pointer called `count`.

```python
count = 0
```

This pointer represents the next available position for a non-zero element.

Traverse the entire modified array.

```python
for i in range(len(nums)):
```

Check whether the current element is positive.

```python
if nums[i] > 0:
```

Since the problem guarantees non-negative integers, every non-zero element must be positive.

Swap the current non-zero element with the element at index `count`.

```python
nums[i], nums[count] = nums[count], nums[i]
```

Then increment the pointer.

```python
count += 1
```

When a zero is encountered, no swapping or pointer increment occurs.

By the end of the traversal, all non-zero elements are positioned at the beginning and all zeros are positioned at the end.

## Variables Used

| Variable | Purpose |
|---|---|
| `nums` | Original array modified in-place |
| `i` | Current traversal index |
| `count` | Next available position for a non-zero element |

## Algorithm

1. Initialize `count = 0`.
2. Traverse the array from index `0` to `n - 2`.
3. Compare each element with its adjacent element.
4. If both elements are equal:
   - Multiply the current element by two.
   - Set the next element to zero.
5. Complete all adjacent element operations.
6. Traverse the entire modified array.
7. Whenever a positive element is encountered:
   - Swap it with the element at index `count`.
   - Increment `count`.
8. Skip zero-valued elements.
9. Return the modified array.

## Python Solution

```python
class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        count = 0

        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                nums[i] = nums[i] * 2
                nums[i + 1] = 0

        for i in range(len(nums)):
            if nums[i] > 0:
                nums[i], nums[count] = nums[count], nums[i]
                count += 1

        return nums
```

---

## Complete Step-by-Step Dry Run

### Input

```python
nums = [1,2,2,1,1,0]
```

### Initialization

```python
count = 0
len(nums) = 6
```

```text
Index:   0   1   2   3   4   5
Array:  [1,  2,  2,  1,  1,  0]
```

# Phase 1 — Applying Operations

The first loop executes:

```python
for i in range(len(nums) - 1):
```

Substituting the array length:

```python
for i in range(5):
```

The loop processes indices `0`, `1`, `2`, `3` and `4`.

### Iteration 1

```python
i = 0
nums = [1,2,2,1,1,0]
```

Evaluate the condition:

```text
nums[i] == nums[i + 1]

nums[0] == nums[1]

1 == 2

False
```

The `if` block is skipped.

No multiplication or replacement occurs.

**Array after iteration 1:**

```python
[1,2,2,1,1,0]
```

---

### Iteration 2

```python
i = 1
nums = [1,2,2,1,1,0]
```

Evaluate the condition:

```text
nums[i] == nums[i + 1]

nums[1] == nums[2]

2 == 2

True
```

The adjacent elements are equal.

Execute:

```python
nums[i] = nums[i] * 2
```

Substitute the index:

```text
nums[1] = nums[1] * 2
nums[1] = 2 * 2
nums[1] = 4
```

Intermediate array:

```python
[1,4,2,1,1,0]
```

Execute:

```python
nums[i + 1] = 0
```

Substitute the index:

```python
nums[2] = 0
```

**Array after iteration 2:**

```python
[1,4,0,1,1,0]
```

---

### Iteration 3

```python
i = 2
nums = [1,4,0,1,1,0]
```

Evaluate the condition:

```text
nums[i] == nums[i + 1]

nums[2] == nums[3]

0 == 1

False
```

The condition is false, so no operation occurs.

**Array after iteration 3:**

```python
[1,4,0,1,1,0]
```

This iteration demonstrates why operations must be performed sequentially.

The value at index `2` was originally `2`, but the previous iteration modified it to zero.

The current comparison must use the updated value.

---

### Iteration 4

```python
i = 3
nums = [1,4,0,1,1,0]
```

Evaluate the condition:

```text
nums[i] == nums[i + 1]

nums[3] == nums[4]

1 == 1

True
```

Execute:

```python
nums[i] = nums[i] * 2
```

Substitute the index:

```text
nums[3] = nums[3] * 2
nums[3] = 1 * 2
nums[3] = 2
```

Intermediate array:

```python
[1,4,0,2,1,0]
```

Execute:

```python
nums[i + 1] = 0
```

Substitute the index:

```python
nums[4] = 0
```

**Array after iteration 4:**

```python
[1,4,0,2,0,0]
```

---

### Iteration 5

```python
i = 4
nums = [1,4,0,2,0,0]
```

Evaluate the condition:

```text
nums[i] == nums[i + 1]

nums[4] == nums[5]

0 == 0

True
```

Execute:

```python
nums[i] = nums[i] * 2
```

Substitute the index:

```text
nums[4] = nums[4] * 2
nums[4] = 0 * 2
nums[4] = 0
```

Execute:

```python
nums[i + 1] = 0
```

Substitute the index:

```python
nums[5] = 0
```

Although the condition is true, the array remains unchanged because both elements are zero.

**Array after iteration 5:**

```python
[1,4,0,2,0,0]
```

### Phase 1 Completion

The first loop has processed all five adjacent pairs.

```python
nums = [1,4,0,2,0,0]
count = 0
```

All required operations have been completed.

The next phase moves zeros to the end.

## Phase 1 Execution Table

| Iteration | `i` | `nums[i]` | `nums[i+1]` | Condition | Operation | Array After |
|---:|---:|---:|---:|---|---|---|
| 1 | 0 | 1 | 2 | False | Skip | `[1,2,2,1,1,0]` |
| 2 | 1 | 2 | 2 | True | Double 2 and set next to 0 | `[1,4,0,1,1,0]` |
| 3 | 2 | 0 | 1 | False | Skip | `[1,4,0,1,1,0]` |
| 4 | 3 | 1 | 1 | True | Double 1 and set next to 0 | `[1,4,0,2,0,0]` |
| 5 | 4 | 0 | 0 | True | Double 0 and set next to 0 | `[1,4,0,2,0,0]` |

---

# Phase 2 — Moving Zeros to the End

### Initial State

```python
nums = [1,4,0,2,0,0]
count = 0
```

The second loop executes:

```python
for i in range(len(nums)):
```

Substituting the array length:

```python
for i in range(6):
```

The loop processes all six indices.

### Iteration 1

```python
i = 0
count = 0
nums = [1,4,0,2,0,0]
```

Evaluate the condition:

```text
nums[i] > 0

nums[0] > 0

1 > 0

True
```

Execute the swap:

```python
nums[i], nums[count] = nums[count], nums[i]
```

Substitute the indices:

```python
nums[0], nums[0] = nums[0], nums[0]
```

Both pointers refer to the same position.

Therefore, a self-swap occurs and the array remains unchanged.

Update the pointer:

```text
count += 1
count = 0 + 1
count = 1
```

**State after iteration 1:**

```python
nums = [1,4,0,2,0,0]
count = 1
```

---

### Iteration 2

```python
i = 1
count = 1
nums = [1,4,0,2,0,0]
```

Evaluate the condition:

```text
nums[i] > 0

nums[1] > 0

4 > 0

True
```

Execute the swap:

```python
nums[1], nums[1] = nums[1], nums[1]
```

Another self-swap occurs.

Update the pointer:

```text
count += 1
count = 1 + 1
count = 2
```

**State after iteration 2:**

```python
nums = [1,4,0,2,0,0]
count = 2
```

The first two non-zero elements have been correctly positioned.

---

### Iteration 3

```python
i = 2
count = 2
nums = [1,4,0,2,0,0]
```

Evaluate the condition:

```text
nums[i] > 0

nums[2] > 0

0 > 0

False
```

The current element is zero.

The entire `if` block is skipped.

No swap occurs and `count` remains unchanged.

**State after iteration 3:**

```python
nums = [1,4,0,2,0,0]
count = 2
```

The pointer `count` now identifies the first available position for the next non-zero element.

---

### Iteration 4

```python
i = 3
count = 2
nums = [1,4,0,2,0,0]
```

Evaluate the condition:

```text
nums[i] > 0

nums[3] > 0

2 > 0

True
```

Execute the swap:

```python
nums[i], nums[count] = nums[count], nums[i]
```

Substitute the indices:

```python
nums[3], nums[2] = nums[2], nums[3]
```

The values being swapped are `2` and `0`.

```text
Before:

Index:    0   1   2   3   4   5
Array:   [1,  4,  0,  2,  0,  0]
                  ^   ^
                count i

After:

Index:    0   1   2   3   4   5
Array:   [1,  4,  2,  0,  0,  0]
```

Update the pointer:

```text
count += 1
count = 2 + 1
count = 3
```

**State after iteration 4:**

```python
nums = [1,4,2,0,0,0]
count = 3
```

All non-zero elements have now been positioned at the beginning.

---

### Iteration 5

```python
i = 4
count = 3
nums = [1,4,2,0,0,0]
```

Evaluate the condition:

```text
nums[i] > 0

nums[4] > 0

0 > 0

False
```

No swapping or pointer increment occurs.

**State after iteration 5:**

```python
nums = [1,4,2,0,0,0]
count = 3
```

---

### Iteration 6

```python
i = 5
count = 3
nums = [1,4,2,0,0,0]
```

Evaluate the condition:

```text
nums[i] > 0

nums[5] > 0

0 > 0

False
```

The `if` block is skipped.

**State after iteration 6:**

```python
nums = [1,4,2,0,0,0]
count = 3
```

### Loop Termination

All six elements have been processed.

The second loop terminates and the function executes:

```python
return nums
```

### Final Output

```python
[1,4,2,0,0,0]
```

## Phase 2 Execution Table

| Iteration | `i` | `count` Before | Current Value | Condition | Operation | Array After | `count` After |
|---:|---:|---:|---:|---|---|---|---:|
| 1 | 0 | 0 | 1 | True | Swap indices 0 and 0 | `[1,4,0,2,0,0]` | 1 |
| 2 | 1 | 1 | 4 | True | Swap indices 1 and 1 | `[1,4,0,2,0,0]` | 2 |
| 3 | 2 | 2 | 0 | False | Skip | `[1,4,0,2,0,0]` | 2 |
| 4 | 3 | 2 | 2 | True | Swap indices 3 and 2 | `[1,4,2,0,0,0]` | 3 |
| 5 | 4 | 3 | 0 | False | Skip | `[1,4,2,0,0,0]` | 3 |
| 6 | 5 | 3 | 0 | False | Skip | `[1,4,2,0,0,0]` | 3 |

---

## Complete Array Transformation

```text
Initial array
[1, 2, 2, 1, 1, 0]
       |
       | Combine equal adjacent elements
       v
[1, 4, 0, 1, 1, 0]
       |
       | Continue applying operations
       v
[1, 4, 0, 2, 0, 0]
       |
       | Move non-zero elements forward
       v
[1, 4, 2, 0, 0, 0]

Final result
```

## Visual Representation of Pointer Movement

During the second phase, the array is divided into three regions.

```text
+------------------+-------------+----------------+
| Non-Zero Values  |    Zeros    | Unprocessed    |
+------------------+-------------+----------------+
                   ^             ^
                 count           i
```

| Region | Index Range | Contents |
|---|---|---|
| First | `0` to `count - 1` | Processed non-zero elements |
| Second | `count` to `i - 1` | Processed zeros |
| Third | `i` to `n - 1` | Unprocessed elements |

When a non-zero element is encountered, it is moved to index `count`, extending the non-zero region.

When a zero is encountered, the traversal continues without incrementing `count`.

After the traversal, the unprocessed region becomes empty.

```text
+------------------+------------------+
| Non-Zero Values  |      Zeros       |
|     1, 4, 2      |     0, 0, 0      |
+------------------+------------------+
```

## Why the Operations Must Be Sequential

Consider:

```python
nums = [2,2,2]
```

At index zero:

```text
2 == 2 → True
```

Apply the operation:

```python
[4,0,2]
```

At index one:

```text
0 == 2 → False
```

The remaining `2` is not combined because the previous operation has already modified its adjacent element.

After moving zeros:

```python
[4,2,0]
```

This demonstrates why comparisons must use the current modified array rather than the original values.

## Why the Relative Order Is Preserved

The second loop processes elements from left to right.

Every non-zero element is placed into the next available position indicated by `count`.

For example:

```python
nums = [1,4,0,2,0,0]
```

The non-zero elements are encountered in this order:

```python
[1,4,2]
```

They are placed at indices zero, one and two in the same order.

Therefore, the final result preserves the relative order of all non-zero elements.

## Why `nums[i] > 0` Works

My implementation uses:

```python
if nums[i] > 0:
```

The problem guarantees that all input elements are non-negative.

The multiplication and zero-replacement operations also preserve this property.

Therefore, every non-zero element is positive.

Under these constraints, the following two conditions are equivalent:

```python
nums[i] > 0
```

```python
nums[i] != 0
```

For a general array that could contain negative numbers, `nums[i] != 0` would be necessary to retain every non-zero element.

---

## Correctness of the Algorithm

### Phase 1 Correctness

The first loop visits every index required by the problem, from zero to `n - 2`.

At each index, it compares the current element with its immediate successor.

If both elements are equal, it performs exactly the required multiplication and zero-replacement operations.

Because each operation is performed directly on the original array, subsequent iterations use the updated values.

Therefore, after the first loop, all operations have been applied correctly and in the required order.

### Phase 2 Initialization

Initially:

```python
count = 0
```

No non-zero elements have been classified.

The processed region is empty.

### Maintaining the Non-Zero Region

Before each iteration, the elements before index `count` are the non-zero elements encountered so far, in their original order.

If the current element is positive, swapping it with the element at index `count` places it immediately after the previously retained non-zero elements.

Incrementing `count` extends the valid non-zero region.

If the current element is zero, the pointer remains unchanged.

This maintains the correct separation between processed non-zero elements and processed zeros.

### Termination

After processing all elements:

- Every required adjacent operation has been completed.
- All non-zero elements appear before all zeros.
- The relative order of non-zero elements is preserved.
- The original array length remains unchanged.
- No elements from the second phase are lost because rearrangement is performed using swaps.

Therefore, the algorithm produces the required output.

---

## Additional Dry Run — Consecutive Equal Elements

### Input

```python
nums = [1,1,1,1]
```

### Phase 1

| `i` | Comparison | Condition | Array After |
|---:|---|---|---|
| 0 | `1 == 1` | True | `[2,0,1,1]` |
| 1 | `0 == 1` | False | `[2,0,1,1]` |
| 2 | `1 == 1` | True | `[2,0,2,0]` |

### Phase 2

| `i` | Current Value | `count` Before | Action | Array After | `count` After |
|---:|---:|---:|---|---|---:|
| 0 | 2 | 0 | Self-swap | `[2,0,2,0]` | 1 |
| 1 | 0 | 1 | Skip | `[2,0,2,0]` | 1 |
| 2 | 2 | 1 | Swap indices 2 and 1 | `[2,2,0,0]` | 2 |
| 3 | 0 | 2 | Skip | `[2,2,0,0]` | 2 |

### Final Output

```python
[2,2,0,0]
```

## Additional Dry Run — All Elements Are Zero

### Input

```python
nums = [0,0,0]
```

During the first phase, every adjacent comparison is true.

However:

```text
0 × 2 = 0
```

The array remains unchanged.

During the second phase, every condition is false because:

```text
0 > 0 → False
```

The pointer `count` remains zero.

### Final Output

```python
[0,0,0]
```

---

## Complexity Analysis

Let `n` represent the length of the input array.

### Time Complexity

The first loop performs `n - 1` iterations.

```python
for i in range(len(nums) - 1):
```

Each iteration performs a constant number of comparisons and assignments.

Therefore:

```text
Phase 1 = O(n)
```

The second loop performs `n` iterations.

```python
for i in range(len(nums)):
```

Each iteration performs a constant number of comparisons, swaps and pointer updates.

Therefore:

```text
Phase 2 = O(n)
```

Combining both phases:

```text
Total iterations = (n - 1) + n
                 = 2n - 1

T(n) = O(n) + O(n)
     = O(2n)
     = O(n)
```

**Final Time Complexity: O(n)**

### Why Two Loops Do Not Produce O(n²)

The loops are consecutive rather than nested.

```text
Consecutive loops:

O(n) + O(n) = O(n)
```

Nested loops would require multiplying their iteration counts.

```text
Nested loops:

O(n) × O(n) = O(n²)
```

Since the second loop executes only after the first loop finishes, the overall complexity remains linear.

### Space Complexity

The implementation uses only a fixed number of additional variables:

```python
count = 0
```

The traversal index `i` also requires constant space.

All multiplication, replacement and swapping operations are performed directly within the original array.

No additional lists, dictionaries, sets or recursive calls are required.

```text
S(n) = O(1)
```

**Final Auxiliary Space Complexity: O(1)**

### Best, Average and Worst Cases

| Case | Time Complexity | Auxiliary Space |
|---|---|---|
| Best Case | O(n) | O(1) |
| Average Case | O(n) | O(1) |
| Worst Case | O(n) | O(1) |

Both loops execute their complete traversal regardless of the arrangement of elements.

## Optimality

The implementation achieves optimal asymptotic complexity because:

- Every required adjacent pair is examined.
- All elements are processed during rearrangement.
- No additional arrays are created.
- Each comparison and swap takes constant time.
- The original array is modified directly.

Although the two phases can be combined into a single traversal with additional boundary handling, the theoretical time and auxiliary space complexities would remain the same.

---

## Edge Cases

| Input | Expected Output | Scenario |
|---|---|---|
| `[1,2,2,1,1,0]` | `[1,4,2,0,0,0]` | Mixed values |
| `[0,1]` | `[1,0]` | Leading zero |
| `[1,0]` | `[1,0]` | Trailing zero |
| `[2,2]` | `[4,0]` | Minimum equal pair |
| `[2,2,2]` | `[4,2,0]` | Sequential operations |
| `[1,1,1,1]` | `[2,2,0,0]` | Multiple equal pairs |
| `[0,0,0]` | `[0,0,0]` | All zeros |
| `[1,2,3]` | `[1,2,3]` | No operations required |
| `[0,2,2,0]` | `[4,0,0,0]` | Equal elements between zeros |
| `[4,4,4,4]` | `[8,8,0,0]` | Repeated equal elements |
| `[1,1,2,2,3,3]` | `[2,4,6,0,0,0]` | Multiple distinct groups |
| `[0,1,0,2,0,3]` | `[1,2,3,0,0,0]` | Alternating zeros |
| `[1000,1000]` | `[2000,0]` | Maximum input values |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 36/36 |
| Runtime | 1 ms |
| Runtime Beats | 67.66% |
| Memory Usage | 19.34 MB |
| Memory Beats | 27.80% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| In-Place | Yes |
| Number of Passes | 2 |
| Relative Order Preserved | Yes |
| Submission Date | December 17, 2026 |
| Submission Time | 11:24 PM |

## Performance Analysis

The submitted solution achieved a runtime of 1 ms and memory usage of 19.34 MB.

By modifying the array directly, the implementation avoids allocating additional storage for the rearranged elements.

Although the algorithm contains two loops, both are linear traversals and therefore maintain O(n) time complexity.

The recorded memory usage includes the Python runtime, input storage and execution environment. It does not indicate that the algorithm requires linear auxiliary space.

LeetCode runtime and memory measurements may vary between submissions.

## Comparison of Possible Approaches

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Additional result list | O(n) | O(n) |
| Repeatedly shifting zeros | O(n²) worst case | O(1) |
| Two-pass in-place rearrangement | O(n) | O(1) |
| Combined single-pass approach | O(n) | O(1) |

I retained my independently developed two-pass implementation because it achieves optimal asymptotic complexity while keeping the two operations logically separated and easy to understand.

The combined single-pass approach remains a possible further improvement in the number of traversals, but it would not improve the asymptotic complexity.

---

## Comparison With Previously Solved Problems

| Problem | Main Technique | Time | Auxiliary Space |
|---|---|---|---|
| #283 — Move Zeroes | Stable in-place rearrangement | O(n) | O(1) |
| #27 — Remove Element | Conditional in-place filtering | O(n) | O(1) |
| #75 — Sort Colors | Three-way partitioning | O(n) | O(1) |
| #905 — Sort Array By Parity | Two-way partitioning | O(n) | O(1) |
| #80 — Remove Duplicates from Sorted Array II | Stable in-place filtering | O(n) | O(1) |
| #2460 — Apply Operations to an Array | Simulation and in-place rearrangement | O(n) | O(1) |

## Connection With Move Zeroes

The second phase of this problem follows the same fundamental concept as LeetCode 283 — Move Zeroes.

Both problems require moving zeros to the end while preserving the relative order of non-zero elements.

The difference is that this problem requires additional adjacent element operations before rearrangement.

By recognizing this connection, I was able to combine an existing array manipulation pattern with a new simulation requirement.

## Connection With Sort Array By Parity

In Sort Array By Parity, I used a pointer to track the next available position for an even number.

In this problem, I used the same pointer concept to track the next available position for a non-zero element.

```python
# Sort Array By Parity
if nums[i] % 2 == 0:
```

```python
# Apply Operations to an Array
if nums[i] > 0:
```

The filtering conditions are different, but both implementations use conditional swapping and pointer movement.

This demonstrates how a single algorithmic pattern can be adapted to multiple problems.

---

## Mistakes and Observations

I developed a correct implementation on my first attempt without requiring algorithmic hints or logical corrections.

However, there were several important considerations in the implementation.

### 1. Preventing Index Errors

The first loop uses:

```python
range(len(nums) - 1)
```

This ensures that `nums[i + 1]` always refers to a valid index.

### 2. Maintaining Sequential Operations

Each operation modifies the original array immediately.

The next comparison uses the updated values rather than the original values.

### 3. Preserving Relative Order

The second traversal processes non-zero elements from left to right, ensuring that their relative order remains unchanged.

### 4. Conditional Pointer Movement

The pointer `count` increases only when a non-zero element is encountered.

Zeros do not cause the pointer to advance.

### 5. Understanding Consecutive Loops

Although the implementation contains two loops, the overall time complexity remains O(n) because the loops