# LeetCode 80 — Remove Duplicates from Sorted Array II

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 80 |
| Difficulty | Medium |
| Language | Python |
| Topics | Arrays, Two Pointers, In-Place Modification |
| Approach | Consecutive Frequency Counting |
| Status | Accepted |
| Date Solved | December 17, 2026 |
| Problem Link | [Remove Duplicates from Sorted Array II](https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/) |

## Problem Statement

Given a sorted integer array `nums`, remove duplicates in-place so that each unique element appears at most twice.

The relative order of the remaining elements must be preserved.

Return `k`, representing the number of valid elements remaining in the array.

The first `k` elements of `nums` must contain the final result. Elements beyond index `k - 1` do not matter.

The problem must be solved using constant auxiliary space without allocating another array.

## Examples

### Example 1

```python
Input: nums = [1,1,1,2,2,3]
Output: 5
nums = [1,1,2,2,3,_]
```

### Example 2

```python
Input: nums = [0,0,1,1,1,1,2,3,3]
Output: 7
nums = [0,0,1,1,2,3,3,_,_]
```

### Example 3

```python
Input: nums = [1,1,1,1]
Output: 2
nums = [1,1,_,_]
```

## Constraints

- `1 <= nums.length <= 30000`
- `-10000 <= nums[i] <= 10000`
- The input array is sorted in non-decreasing order.
- Each distinct element can appear at most twice in the valid portion of the array.
- The original array must be modified in-place.

---

## Initial Thought Process

The main objective of this problem is to retain only the first two occurrences of every distinct element.

Since the input array is already sorted, identical elements appear consecutively.

For example:

```python
nums = [1,1,1,1,2,2,2,3]
```

The required result is:

```python
[1,1,2,2,3]
```

The number of valid elements is:

```python
k = 5
```

I initially identified that a counter could be used to track the number of consecutive occurrences of each element.

```python
p = 0
```

Whenever the same element appears again, the counter increases.

```python
p += 1
```

I also identified the condition required to retain an element:

```python
if p <= 2:
```

However, I needed guidance to convert this counting logic into an in-place array modification algorithm.

## Difficulties Faced

### 1. Resetting the Counter

When the current element changes, the occurrence counter must restart.

For example:

```text
Element:  1  1  1  1  2  2  2  3
Count:    1  2  3  4  1  2  3  1
```

I initially considered resetting the counter to zero.

However, when a new number is encountered, its first occurrence has already been found.

Therefore, the counter can directly be initialized to one.

```python
p = 1
```

### 2. Understanding Indexes and Values

While developing the in-place modification logic, I initially suggested:

```python
nums[i] = k
```

This was incorrect because `k` represents an index rather than the element that needs to be retained.

For example:

```python
nums = [1,1,1,2,2,3]

k = 2
i = 3
```

The objective is to copy the valid element at index `i` into the available position at index `k`.

The correct operation is:

```python
nums[k] = nums[i]
```

Substituting the indices:

```python
nums[2] = nums[3]
```

The array becomes:

```python
[1,1,2,2,2,3]
```

This helped me understand the difference between an index and the value stored at that index.

### 3. Updating the Writing Pointer

After placing a valid element, the writing pointer must move to the next available position.

```python
k += 1
```

When an element occurs more than twice, the element is skipped and `k` remains unchanged.

### 4. Detecting a New Element

I initially considered comparing the current element with `nums[k]`.

However, `k` represents the next available writing position and does not necessarily refer to the previous element encountered during traversal.

Since the array is being modified, storing the previous original value in a separate variable provides a straightforward way to detect consecutive duplicates.

```python
prev = None
```

The current element is compared with `prev`.

```python
if nums[i] == prev:
    p += 1
else:
    p = 1
```

The previous value is then updated before performing any in-place assignment.

```python
prev = nums[i]
```

---

## Final Approach — Two Pointers and Consecutive Frequency Counting

The solution uses two pointers, a counter and a variable to store the previously encountered element.

| Variable | Initial Value | Purpose |
|---|---|---|
| `i` | 0 | Traverses the original array |
| `k` | 0 | Tracks the next available position for a valid element |
| `p` | 0 | Counts consecutive occurrences of the current number |
| `prev` | None | Stores the previously encountered number |

## Understanding the Approach

### Case 1 — Current Element Equals Previous Element

```python
if nums[i] == prev:
    p += 1
```

If the current element matches the previous element, another occurrence of the same number has been found.

The counter increases by one.

### Case 2 — Current Element Is Different

```python
else:
    p = 1
```

When a different element is encountered, the previous group has ended.

The new element starts with an occurrence count of one.

### Updating the Previous Element

```python
prev = nums[i]
```

This stores the current original value for comparison during the next iteration.

Updating `prev` before modifying the array ensures that the occurrence counter continues to track the original sequence correctly.

### Case 3 — Valid Occurrence

```python
if p <= 2:
    nums[k] = nums[i]
    k += 1
```

If the current element has appeared at most twice:

- Copy it into the next available valid position.
- Increment the writing pointer.

### Case 4 — Excess Duplicate

When `p` exceeds two, the condition becomes false.

No assignment occurs, and the writing pointer remains unchanged.

The traversal continues to the next element.

## Algorithm

1. Initialize `k = 0`, `p = 0` and `prev = None`.
2. Traverse the array using the index `i`.
3. Compare the current element with `prev`.
4. If both elements are equal, increment `p`.
5. Otherwise, reset `p` to one.
6. Update `prev` with the current element.
7. If `p <= 2`, copy the current element into `nums[k]`.
8. Increment `k` only after retaining a valid element.
9. Continue until all elements have been processed.
10. Return `k`.

## Python Solution

```python
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        p = 0
        prev = None

        for i in range(len(nums)):
            if nums[i] == prev:
                p += 1
            else:
                p = 1

            prev = nums[i]

            if p <= 2:
                nums[k] = nums[i]
                k += 1

        return k
```

The function returns the number of valid elements rather than returning the complete array.

---

## Complete Step-by-Step Dry Run

### Input

```python
nums = [1,1,1,2,2,3]
```

### Initialization

```python
k = 0
p = 0
prev = None
len(nums) = 6
```

The loop traverses indices zero through five.

```text
Index:    0   1   2   3   4   5
Array:   [1,  1,  1,  2,  2,  3]
          ^
         i,k
```

### Iteration 1

**Current state:**

```python
i = 0
k = 0
p = 0
prev = None
nums = [1,1,1,2,2,3]
```

**Evaluate the first condition:**

```text
nums[i] == prev
nums[0] == None
1 == None
False
```

The `else` block executes.

```python
p = 1
```

Update the previous element:

```python
prev = nums[0]
prev = 1
```

**Evaluate the second condition:**

```text
p <= 2
1 <= 2
True
```

Execute:

```python
nums[k] = nums[i]
nums[0] = nums[0]
```

Both indices refer to the same position, so the array remains unchanged.

Update the writing pointer:

```text
k += 1
k = 0 + 1
k = 1
```

**State after iteration 1:**

```python
nums = [1,1,1,2,2,3]
k = 1
p = 1
prev = 1
```

Valid portion:

```python
[1]
```

---

### Iteration 2

**Current state:**

```python
i = 1
k = 1
p = 1
prev = 1
nums = [1,1,1,2,2,3]
```

**Evaluate the first condition:**

```text
nums[i] == prev
nums[1] == 1
1 == 1
True
```

Increment the occurrence counter:

```text
p += 1
p = 1 + 1
p = 2
```

The `else` block is skipped.

Update the previous element:

```python
prev = nums[1]
prev = 1
```

**Evaluate the second condition:**

```text
p <= 2
2 <= 2
True
```

Execute:

```python
nums[k] = nums[i]
nums[1] = nums[1]
```

The array remains unchanged.

Update the writing pointer:

```text
k += 1
k = 1 + 1
k = 2
```

**State after iteration 2:**

```python
nums = [1,1,1,2,2,3]
k = 2
p = 2
prev = 1
```

Valid portion:

```python
[1,1]
```

The maximum allowed occurrences of `1` have been retained.

---

### Iteration 3

**Current state:**

```python
i = 2
k = 2
p = 2
prev = 1
nums = [1,1,1,2,2,3]
```

**Evaluate the first condition:**

```text
nums[i] == prev
nums[2] == 1
1 == 1
True
```

Increment the occurrence counter:

```text
p += 1
p = 2 + 1
p = 3
```

The `else` block is skipped.

Update the previous element:

```python
prev = nums[2]
prev = 1
```

**Evaluate the second condition:**

```text
p <= 2
3 <= 2
False
```

The assignment and pointer increment are skipped.

```python
# nums[k] = nums[i] is not executed
# k += 1 is not executed
```

**State after iteration 3:**

```python
nums = [1,1,1,2,2,3]
k = 2
p = 3
prev = 1
```

Valid portion:

```python
[1,1]
```

The third occurrence of `1` is excluded from the valid portion.

---

### Iteration 4

**Current state:**

```python
i = 3
k = 2
p = 3
prev = 1
nums = [1,1,1,2,2,3]
```

**Evaluate the first condition:**

```text
nums[i] == prev
nums[3] == 1
2 == 1
False
```

A new number has been encountered.

The `else` block executes:

```python
p = 1
```

Update the previous element:

```python
prev = nums[3]
prev = 2
```

**Evaluate the second condition:**

```text
p <= 2
1 <= 2
True
```

Execute:

```python
nums[k] = nums[i]
```

Substitute the pointer values:

```python
nums[2] = nums[3]
nums[2] = 2
```

Array transformation:

```text
Before:

Index:    0   1   2   3   4   5
Array:   [1,  1,  1,  2,  2,  3]
                  ^   ^
                  k   i

After:

Index:    0   1   2   3   4   5
Array:   [1,  1,  2,  2,  2,  3]
```

The excess third occurrence of `1` has been overwritten.

Update the writing pointer:

```text
k += 1
k = 2 + 1
k = 3
```

**State after iteration 4:**

```python
nums = [1,1,2,2,2,3]
k = 3
p = 1
prev = 2
```

Valid portion:

```python
[1,1,2]
```

---

### Iteration 5

**Current state:**

```python
i = 4
k = 3
p = 1
prev = 2
nums = [1,1,2,2,2,3]
```

**Evaluate the first condition:**

```text
nums[i] == prev
nums[4] == 2
2 == 2
True
```

Increment the occurrence counter:

```text
p += 1
p = 1 + 1
p = 2
```

The `else` block is skipped.

Update the previous element:

```python
prev = nums[4]
prev = 2
```

**Evaluate the second condition:**

```text
p <= 2
2 <= 2
True
```

Execute:

```python
nums[k] = nums[i]
nums[3] = nums[4]
nums[3] = 2
```

The value at index three is already `2`, so there is no visible change.

Update the writing pointer:

```text
k += 1
k = 3 + 1
k = 4
```

**State after iteration 5:**

```python
nums = [1,1,2,2,2,3]
k = 4
p = 2
prev = 2
```

Valid portion:

```python
[1,1,2,2]
```

---

### Iteration 6

**Current state:**

```python
i = 5
k = 4
p = 2
prev = 2
nums = [1,1,2,2,2,3]
```

**Evaluate the first condition:**

```text
nums[i] == prev
nums[5] == 2
3 == 2
False
```

The `else` block executes:

```python
p = 1
```

Update the previous element:

```python
prev = nums[5]
prev = 3
```

**Evaluate the second condition:**

```text
p <= 2
1 <= 2
True
```

Execute:

```python
nums[k] = nums[i]
nums[4] = nums[5]
nums[4] = 3
```

Array transformation:

```text
Before:

Index:    0   1   2   3   4   5
Array:   [1,  1,  2,  2,  2,  3]
                          ^   ^
                          k   i

After:

Index:    0   1   2   3   4   5
Array:   [1,  1,  2,  2,  3,  3]
```

Update the writing pointer:

```text
k += 1
k = 4 + 1
k = 5
```

**State after iteration 6:**

```python
nums = [1,1,2,2,3,3]
k = 5
p = 1
prev = 3
```

Valid portion:

```python
[1,1,2,2,3]
```

---

### Loop Termination

The loop has processed all six elements.

```python
range(len(nums)) = range(6)
```

No additional iterations remain.

The function executes:

```python
return k
```

### Final Result

```python
k = 5
```

Actual modified array:

```python
[1,1,2,2,3,3]
```

Required valid portion:

```python
[1,1,2,2,3]
```

The last element does not matter because LeetCode evaluates only the first `k` elements.

## Complete Execution Table

| Iteration | `i` | Current | `prev` Before | `p` After | `p <= 2` | Operation | `k` After |
|---:|---:|---:|---|---:|---|---|---:|
| 1 | 0 | 1 | None | 1 | True | `nums[0] = nums[0]` | 1 |
| 2 | 1 | 1 | 1 | 2 | True | `nums[1] = nums[1]` | 2 |
| 3 | 2 | 1 | 1 | 3 | False | Skip | 2 |
| 4 | 3 | 2 | 1 | 1 | True | `nums[2] = nums[3]` | 3 |
| 5 | 4 | 2 | 2 | 2 | True | `nums[3] = nums[4]` | 4 |
| 6 | 5 | 3 | 2 | 1 | True | `nums[4] = nums[5]` | 5 |
| End | — | — | 3 | 1 | — | Return `k` | 5 |

## Array Transformation Table

| Stage | Actual Array | Valid Portion |
|---|---|---|
| Initial | `[1,1,1,2,2,3]` | `[]` |
| Iteration 1 | `[1,1,1,2,2,3]` | `[1]` |
| Iteration 2 | `[1,1,1,2,2,3]` | `[1,1]` |
| Iteration 3 | `[1,1,1,2,2,3]` | `[1,1]` |
| Iteration 4 | `[1,1,2,2,2,3]` | `[1,1,2]` |
| Iteration 5 | `[1,1,2,2,2,3]` | `[1,1,2,2]` |
| Iteration 6 | `[1,1,2,2,3,3]` | `[1,1,2,2,3]` |

---

## Visual Representation

```text
Original array:

[1, 1, 1, 2, 2, 3]

Occurrence counts:

[1, 2, 3, 1, 2, 1]

Retention decisions:

[Keep, Keep, Skip, Keep, Keep, Keep]

In-place reconstruction:

[1, 1, 2, 2, 3, 3]
 |-----------|  |
 Valid prefix   Ignored

k = 5
```

## Understanding the Reading and Writing Pointers

The reading pointer `i` examines every original element.

The writing pointer `k` advances only when an element satisfies the occurrence restriction.

During traversal:

```text
+---------------+-------------------+----------------+
| Valid prefix  | Processed region  | Unprocessed    |
+---------------+-------------------+----------------+
                ^                   ^
                k                   i
```

| Region | Index Range | Purpose |
|---|---|---|
| Valid prefix | `0` to `k - 1` | Correctly retained elements |
| Processed region outside the valid prefix | `k` to `i - 1` | Values that no longer matter |
| Unprocessed region | `i` to `n - 1` | Elements still to examine |

The writing pointer never moves ahead of the reading pointer before processing the current element.

Therefore, assigning `nums[k] = nums[i]` cannot overwrite an element that has not yet been examined.

## Why the Previous Element Is Stored Separately

Because the array is modified during traversal, some previously processed positions may no longer contain their original values.

The variable `prev` explicitly retains the last encountered original value.

```python
prev = nums[i]
```

This allows the algorithm to track consecutive occurrences without depending on modified positions.

It also makes the counter logic easier to understand.

## Why the Sorted Array Matters

Consider an unsorted array:

```python
[1,2,1,2,1]
```

The consecutive occurrence counter would reset whenever the value changes, even if that value had appeared earlier.

Therefore, this approach would not correctly enforce the occurrence limit for an arbitrary unsorted array.

However, because the problem guarantees sorted input:

```python
[1,1,1,2,2]
```

All occurrences of each distinct number are grouped together.

This eliminates the need for a frequency dictionary.

---

## Correctness of the Algorithm

### Initialization

Initially:

```python
k = 0
p = 0
prev = None
```

The valid prefix is empty, and no elements have been examined.

### Maintaining the Occurrence Counter

For every original element:

- If it matches `prev`, the current occurrence count increases.
- Otherwise, a new group begins and the counter becomes one.

Because the array is sorted, this accurately tracks the occurrence number within each group.

### Maintaining the Valid Prefix

When `p <= 2`, the current element is written into `nums[k]`.

The writing pointer increases by one, extending the valid prefix.

When `p > 2`, no element is written, so the existing valid prefix remains unchanged.

Elements are retained in their original traversal order.

### Preventing Unprocessed Elements From Being Overwritten

Before processing each element, `k <= i`.

Therefore, the assignment only writes to a previously processed position or the current position.

No future input elements are overwritten.

### Termination

After all elements have been processed:

- Each distinct element appears at most twice in the valid prefix.
- Every permitted occurrence has been retained.
- The original relative order has been preserved.
- `k` represents the exact number of retained elements.

Therefore, returning `k` produces the required result.

---

## Additional Dry Run — All Elements Identical

### Input

```python
nums = [7,7,7,7,7]
```

### Execution

| `i` | Current | `p` | Condition | Action | `k` |
|---:|---:|---:|---|---|---:|
| 0 | 7 | 1 | True | Keep | 1 |
| 1 | 7 | 2 | True | Keep | 2 |
| 2 | 7 | 3 | False | Skip | 2 |
| 3 | 7 | 4 | False | Skip | 2 |
| 4 | 7 | 5 | False | Skip | 2 |

Final result:

```python
k = 2
```

Valid portion:

```python
[7,7]
```

The original array may remain physically unchanged, but only its first two positions are considered valid.

## Additional Dry Run — No Duplicates

### Input

```python
nums = [1,2,3,4]
```

| `i` | Current | `prev` Before | `p` | Action | `k` |
|---:|---:|---|---:|---|---:|
| 0 | 1 | None | 1 | Keep | 1 |
| 1 | 2 | 1 | 1 | Keep | 2 |
| 2 | 3 | 2 | 1 | Keep | 3 |
| 3 | 4 | 3 | 1 | Keep | 4 |

Final result:

```python
k = 4
nums = [1,2,3,4]
```

Since every element occurs only once, the entire array is retained.

---

## Complexity Analysis

Let `n` represent the length of the input array.

### Time Complexity

The algorithm traverses the array exactly once.

During each iteration, it performs a constant number of operations:

- Comparing the current element with the previous element.
- Updating the counter.
- Updating the previous element.
- Checking the occurrence limit.
- Performing an assignment when necessary.
- Updating the writing pointer.

| Operation | Complexity |
|---|---|
| Variable initialization | O(1) |
| Array traversal | O(n) |
| Element comparison | O(1) per iteration |
| Counter update | O(1) |
| In-place assignment | O(1) |
| Pointer update | O(1) |
| Returning the result | O(1) |

```text
T(n) = O(1) + O(n × 1)
     = O(n)
```

**Final Time Complexity: O(n)**

### Space Complexity

The algorithm uses only a fixed number of variables:

```python
k = 0
p = 0
prev = None
```

The traversal index `i` also requires constant space.

No additional lists, dictionaries, sets or recursive calls are required.

```text
S(n) = O(1)
```

**Final Auxiliary Space Complexity: O(1)**

### Best, Average and Worst Cases

| Case | Time Complexity | Auxiliary Space |
|---|---|---|
| Best case | O(n) | O(1) |
| Average case | O(n) | O(1) |
| Worst case | O(n) | O(1) |

Even when every element occurs only once or twice, the algorithm must examine all elements.

## Optimality

The solution achieves optimal asymptotic complexity because:

- Every input element is processed exactly once.
- Additional memory does not grow with the input size.
- The array is modified directly.
- Relative order is preserved.
- No repeated searching or sorting is required.

Although the implementation can be simplified using a different two-pointer condition, its time and auxiliary space complexities are already optimal.

---

## Edge Cases

| Input | Expected `k` | Expected Valid Portion | Scenario |
|---|---:|---|---|
| `[1]` | 1 | `[1]` | Single element |
| `[1,1]` | 2 | `[1,1]` | Exactly two occurrences |
| `[1,1,1]` | 2 | `[1,1]` | Excess duplicate |
| `[1,2,3,4]` | 4 | `[1,2,3,4]` | No duplicates |
| `[7,7,7,7]` | 2 | `[7,7]` | All elements identical |
| `[1,1,2,2,3,3]` | 6 | `[1,1,2,2,3,3]` | All groups valid |
| `[1,1,1,2,2,3]` | 5 | `[1,1,2,2,3]` | Mixed occurrences |
| `[0,0,0,1,1,1]` | 4 | `[0,0,1,1]` | Contains zero |
| `[-3,-3,-3,-1,-1,0]` | 5 | `[-3,-3,-1,-1,0]` | Negative numbers |
| `[0,0,1,1,1,1,2,3,3]` | 7 | `[0,0,1,1,2,3,3]` | Multiple duplicate groups |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 170/170 |
| Runtime | 1 ms |
| Runtime Beats | 96.09% |
| Memory Usage | 21.04 MB |
| Memory Beats | 36.32% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| In-Place | Yes |
| Single Pass | Yes |
| Relative Order Preserved | Yes |
| Submission Date | December 17, 2026 |
| Submission Time | 10:51 PM |

## Performance Analysis

The accepted solution achieved a runtime of 1 ms, beating 96.09% of recorded Python submissions at the time of submission.

The recorded memory usage was 21.04 MB.

Although the algorithm requires constant auxiliary space, LeetCode's memory measurement includes other factors such as the Python runtime and input storage.

The solution avoids allocating additional data structures and processes every element in a single traversal.

Runtime and memory measurements may vary between submissions. Theoretical complexity and correctness remain the primary measures of algorithmic efficiency.

## Comparison of Possible Approaches

| Approach | Time Complexity | Auxiliary Space | In-Place |
|---|---|---|---|
| Repeated deletion of excess duplicates | O(n²) worst case | O(1) | Yes |
| Frequency dictionary and reconstruction | O(n) average | O(n) | Can modify input, but requires extra storage |
| Separate result list | O(n) | O(n) | No |
| Counter and two pointers | O(n) | O(1) | Yes |
| Two-pointer comparison with retained elements | O(n) | O(1) | Yes |

The counter-based approach provides an explicit way to understand how consecutive occurrences can be tracked while reconstructing the valid portion of an array.

## Possible Further Simplification

The same problem can also be solved by comparing the current element with the second-last retained element.

This removes the need for the separate occurrence counter and previous-value variable.

However, both approaches achieve O(n) time and O(1) auxiliary space.

I have retained the counter-based solution as my submitted implementation because it directly represents the counting logic explored while learning this problem.

The simplified approach remains a topic for independent revision.

---

## Comparison With Previously Solved Problems

| Problem | Main Concept | Time | Auxiliary Space |
|---|---|---|---|
| #26 — Remove Duplicates from Sorted Array | Retain one occurrence | O(n) | O(1) |
| #27 — Remove Element | Conditional in-place filtering | O(n) | O(1) |
| #283 — Move Zeroes | In-place rearrangement | O(n) | O(1) |
| #75 — Sort Colors | Three-way partitioning | O(n) | O(1) |
| #905 — Sort Array By Parity | Two-way partitioning | O(n) | O(1) |
| #80 — Remove Duplicates from Sorted Array II | Consecutive occurrence filtering | O(n) | O(1) |

## Difference Between LeetCode 26 and LeetCode 80

| Feature | LeetCode 26 | LeetCode 80 |
|---|---|---|
| Maximum allowed occurrences | 1 | 2 |
| Difficulty | Easy | Medium |
| Input array | Sorted | Sorted |
| In-place modification | Required | Required |
| Return value | Valid element count | Valid element count |
| Optimal time complexity | O(n) | O(n) |
| Optimal auxiliary space | O(1) | O(1) |

Example:

```python
nums = [1,1,1,2,2,3]
```

LeetCode 26:

```python
[1,2,3]
k = 3
```

LeetCode 80:

```python
[1,1,2,2,3]
k = 5
```

Both problems use the concept of maintaining a valid prefix, but the occurrence restrictions are different.

## Difference Between Partitioning and Stable Filtering

In Sort Colors and Sort Array By Parity, swapping elements is sufficient because the relative order within the resulting groups does not need to be preserved.

In this problem, relative order must be preserved.

Instead of swapping, the algorithm copies valid elements into consecutive positions.

```python
nums[k] = nums[i]
```

This allows the algorithm to remove excess occurrences logically while maintaining the original order of retained elements.

---

## Concepts Used

### Consecutive Frequency Counting

Tracking repeated elements using a simple counter instead of allocating a frequency dictionary.

### Two Pointers

Using one pointer for traversal and another for writing valid elements.

### In-Place Modification

```python
nums[k] = nums[i]
```

Reusing the original array to store the result.

### Previous Value Tracking

```python
prev = nums[i]
```

Maintaining the previously encountered original element for duplicate detection.

### Conditional Pointer Movement

```python
if p <= 2:
    nums[k] = nums[i]
    k += 1
```

Advancing the writing pointer only when a valid element is retained.

### Stable Filtering

Removing unwanted occurrences while preserving the original order of valid elements.

### Logical Array Length

Understanding that the physical array length does not need to change when the problem only requires a valid prefix.

### Loop Invariants

Maintaining a correct valid prefix throughout the traversal.

## Key Learnings

- Understanding the importance of sorted input.
- Counting consecutive duplicates without a dictionary.
- Resetting an occurrence counter when a new element appears.
- Distinguishing between array indices and element values.
- Using separate reading and writing pointers.
- Understanding when to increment the writing pointer.
- Skipping unwanted elements without physically deleting them.
- Preserving relative order during in-place modification.
- Tracking previous values while modifying an array.
- Understanding valid prefixes and logical array lengths.
- Achieving linear time and constant auxiliary space.
- Recognizing the relationship between duplicate removal and array filtering.
- Identifying opportunities to simplify an already optimal algorithm.

## Personal Takeaway

I understood the problem requirements and independently identified that a counter could be used to restrict each element to a maximum of two occurrences.

I also identified the condition `p <= 2` and understood that the writing pointer should remain unchanged when an excess duplicate is encountered.

However, I struggled to connect these individual ideas into a complete working implementation.

I needed guidance to understand the writing pointer, correct assignment direction, counter reset and previous-element tracking. The final solution was developed through guided learning, and I referred to the complete implementation before submission.

Although the solution was accepted, I do not consider this problem independently mastered yet.

I need to revisit it without referring to the existing implementation and practice similar in-place filtering problems to strengthen my understanding.

The main lesson from this problem is that identifying the general logic is not enough. I must also be able to translate that logic into correct pointer movement, assignments and executable code independently.

## Conclusion

I completed Remove Duplicates from Sorted Array II using consecutive frequency counting and a two-pointer in-place modification approach.

The solution preserves the original relative order, retains at most two occurrences of each distinct element and returns the correct number of valid elements.

It achieves O(n) time complexity and O(1) auxiliary space complexity.

This problem strengthened my understanding of stable array filtering, logical array boundaries, occurrence counting and reading-versus-writing pointer techniques.

Independent revision is planned to reinforce the implementation.