# LeetCode 905 — Sort Array By Parity

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 905 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Two Pointers, In-Place Partitioning |
| Status | Accepted |
| Date Solved | December 16, 2026 |
| Problem Link | [Sort Array By Parity](https://leetcode.com/problems/sort-array-by-parity/) |

## Problem Statement

Given an integer array `nums`, move all even integers to the beginning of the array, followed by all odd integers.

Return any valid arrangement satisfying this condition.

The relative order of even and odd elements does not need to be preserved.

## Examples

### Example 1

```python
Input: nums = [3,1,2,4]
Output: [2,4,3,1]
```

Other arrangements such as `[4,2,1,3]` and `[2,4,1,3]` are also valid.

### Example 2

```python
Input: nums = [0]
Output: [0]
```

### Example 3

```python
Input: nums = [1,2,3,4,5,6]
Output: [2,4,6,1,5,3]
```

## Constraints

- `1 <= nums.length <= 5000`
- `0 <= nums[i] <= 5000`

---

## Approach — In-Place Two-Pointer Partitioning

### Initial Thought Process

After solving Sort Colors using three pointers, I recognized that this problem could be solved using a similar partitioning technique.

Unlike Sort Colors, this problem only requires dividing the array into two groups: even integers and odd integers.

I decided to maintain a pointer `z` that represents the next available position for an even integer.

While traversing the array, whenever I encounter an even integer, I swap it with the element at index `z` and increment the pointer.

Odd integers do not require any immediate modification because moving even integers towards the beginning automatically places odd integers after them.

This allows the entire rearrangement to be performed directly within the original array without creating additional lists.

I developed and implemented this approach independently on my first attempt.

## Algorithm

1. Initialize the pointer `z = 0`.
2. Traverse the array using the index `i`.
3. Check whether `nums[i]` is divisible by two.
4. If the current element is even:
   - Swap `nums[i]` with `nums[z]`.
   - Increment `z` by one.
5. If the current element is odd, continue to the next iteration.
6. Return the modified array after completing the traversal.

## Python Solution

```python
class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        z = 0

        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[i], nums[z] = nums[z], nums[i]
                z += 1

        return nums
```

---

## Complete Step-by-Step Dry Run

### Input

```python
nums = [3,1,2,4]
```

### Initialization

```python
z = 0
len(nums) = 4
```

The loop traverses indices `0`, `1`, `2` and `3`.

```text
Index:    0   1   2   3
Array:   [3,  1,  2,  4]
          ^
          z
```

### Iteration 1

**Current state:**

```python
i = 0
z = 0
nums = [3,1,2,4]
```

**Evaluate the condition:**

```text
nums[i] % 2 == 0
nums[0] % 2 == 0
3 % 2 == 0
1 == 0
False
```

Since the current element is odd, the `if` block is skipped.

No swapping occurs, and the value of `z` remains unchanged.

**State after iteration 1:**

```python
nums = [3,1,2,4]
z = 0
```

The `for` loop advances `i` to `1`.

---

### Iteration 2

**Current state:**

```python
i = 1
z = 0
nums = [3,1,2,4]
```

**Evaluate the condition:**

```text
nums[i] % 2 == 0
nums[1] % 2 == 0
1 % 2 == 0
1 == 0
False
```

The current element is odd.

No swapping or pointer update is required.

**State after iteration 2:**

```python
nums = [3,1,2,4]
z = 0
```

The `for` loop advances `i` to `2`.

---

### Iteration 3

**Current state:**

```python
i = 2
z = 0
nums = [3,1,2,4]
```

**Evaluate the condition:**

```text
nums[i] % 2 == 0
nums[2] % 2 == 0
2 % 2 == 0
0 == 0
True
```

The current element is even, so the `if` block executes.

**Perform the swap:**

```python
nums[i], nums[z] = nums[z], nums[i]
```

Substitute the pointer values:

```python
nums[2], nums[0] = nums[0], nums[2]
```

The values being swapped are `2` and `3`.

```text
Before:
Index:    0   1   2   3
Array:   [3,  1,  2,  4]
          ^       ^
          z       i

After:
Index:    0   1   2   3
Array:   [2,  1,  3,  4]
```

**Update the pointer:**

```text
z += 1
z = 0 + 1
z = 1
```

**State after iteration 3:**

```python
nums = [2,1,3,4]
z = 1
```

The first even element has been placed at the beginning.

The `for` loop advances `i` to `3`.

---

### Iteration 4

**Current state:**

```python
i = 3
z = 1
nums = [2,1,3,4]
```

**Evaluate the condition:**

```text
nums[i] % 2 == 0
nums[3] % 2 == 0
4 % 2 == 0
0 == 0
True
```

The current element is even.

**Perform the swap:**

```python
nums[i], nums[z] = nums[z], nums[i]
```

Substitute the pointer values:

```python
nums[3], nums[1] = nums[1], nums[3]
```

The values being swapped are `4` and `1`.

```text
Before:
Index:    0   1   2   3
Array:   [2,  1,  3,  4]
              ^       ^
              z       i

After:
Index:    0   1   2   3
Array:   [2,  4,  3,  1]
```

**Update the pointer:**

```text
z += 1
z = 1 + 1
z = 2
```

**State after iteration 4:**

```python
nums = [2,4,3,1]
z = 2
```

Both even elements have been moved to the beginning.

---

### Loop Termination

All four indices have been processed.

The `range(len(nums))` iterator is exhausted, so the loop terminates.

The function executes:

```python
return nums
```

### Final Output

```python
[2,4,3,1]
```

## Complete Execution Table

| Iteration | `i` | `z` Before | Current Value | Condition | Operation | Array After | `z` After |
|---:|---:|---:|---:|---|---|---|---:|
| 1 | 0 | 0 | 3 | `3 % 2 == 0` False | Skip | `[3,1,2,4]` | 0 |
| 2 | 1 | 0 | 1 | `1 % 2 == 0` False | Skip | `[3,1,2,4]` | 0 |
| 3 | 2 | 0 | 2 | `2 % 2 == 0` True | Swap indices 2 and 0 | `[2,1,3,4]` | 1 |
| 4 | 3 | 1 | 4 | `4 % 2 == 0` True | Swap indices 3 and 1 | `[2,4,3,1]` | 2 |
| End | — | 2 | — | Loop exhausted | Return | `[2,4,3,1]` | 2 |

---

## Visual Representation

```text
Initial Array

[3, 1, 2, 4]
 ^
 z

      Traverse odd elements
               |
               v

[3, 1, 2, 4]
 ^     ^
 z     i

       Swap 3 and 2
               |
               v

[2, 1, 3, 4]
    ^     ^
    z     i

       Swap 1 and 4
               |
               v

[2, 4, 3, 1]
       ^
       z

+------+------+
| Even | Odd  |
| 2, 4 | 3, 1 |
+------+------+
```

## Understanding the Two Pointers

| Pointer | Purpose |
|---|---|
| `i` | Traverses and examines every element |
| `z` | Tracks the next available position for an even element |

The pointer `i` advances during every iteration.

The pointer `z` advances only when an even integer is encountered.

Therefore, `z` also represents the number of even elements processed so far.

## Understanding the Array Regions

During execution, the array can be divided into three regions.

```text
+---------------+---------------+----------------+
| Even Elements | Odd Elements  | Unprocessed    |
+---------------+---------------+----------------+
                ^               ^
                z               i
```

| Region | Index Range | Contents |
|---|---|---|
| First | `0` to `z - 1` | Processed even elements |
| Second | `z` to `i - 1` | Processed odd elements |
| Third | `i` to `n - 1` | Unprocessed elements |

Each iteration processes one element and reduces the unprocessed region.

When the traversal finishes, only the even and odd regions remain.

## Why a For Loop Works Here but Not in Sort Colors

In Sort Colors, swapping a `2` with an element from the unprocessed right region could introduce another unclassified element into the current position.

Therefore, the current pointer sometimes needed to remain at the same index.

In this problem, whenever an even element is encountered, it is swapped with an element at index `z`.

Since `z <= i`, the element received from index `z` has either already been classified as odd or is the current even element itself.

There is no need to examine the newly swapped element again.

Therefore, a normal `for` loop is sufficient.

This is an important difference between two-way and three-way partitioning in these implementations.

---

## Correctness of the Algorithm

### Initialization

Initially, `z = 0`, and no elements have been processed.

Both classified regions are empty.

### Processing an Odd Element

When the current element is odd, no swap is performed.

Advancing `i` extends the processed odd region by one element without disturbing the even region.

### Processing an Even Element

When the current element is even, it is swapped into the first available position in the even region.

If `z < i`, the value previously at index `z` is an odd element that has already been processed.

After swapping, incrementing `z` extends the even region while maintaining the odd region.

If `z == i`, the operation is a self-swap, which also preserves correctness.

### Termination

After processing all elements:

- Every element before index `z` is even.
- Every element from index `z` onward is odd.
- Every original element remains in the array.

Therefore, the algorithm correctly partitions the array according to parity.

## Additional Dry Run — Already Partitioned Array

```python
nums = [2,4,1,3]
z = 0
```

| `i` | Current Element | Condition | Operation | Array | `z` After |
|---:|---:|---|---|---|---:|
| 0 | 2 | True | Swap indices 0 and 0 | `[2,4,1,3]` | 1 |
| 1 | 4 | True | Swap indices 1 and 1 | `[2,4,1,3]` | 2 |
| 2 | 1 | False | Skip | `[2,4,1,3]` | 2 |
| 3 | 3 | False | Skip | `[2,4,1,3]` | 2 |

Final output:

```python
[2,4,1,3]
```

The algorithm correctly handles an already partitioned array without changing its arrangement.

---

## Complexity Analysis

Let `n` represent the length of the input array.

### Time Complexity

| Operation | Complexity |
|---|---|
| Pointer initialization | O(1) |
| Array traversal | O(n) |
| Parity checking | O(1) per iteration |
| Swapping | O(1) per swap |
| Pointer increment | O(1) |
| Returning the array | O(1) |

The loop executes exactly `n` times.

Each iteration performs a constant number of operations.

```text
T(n) = O(n × 1)
     = O(n)
```

**Final Time Complexity: O(n)**

### Space Complexity

The algorithm modifies the original array directly.

Only the traversal variable `i` and the partition pointer `z` are required.

No additional arrays, dictionaries or sets are created.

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

Even when all elements are already correctly positioned, the implementation still traverses the entire array.

## Optimality

The solution achieves optimal asymptotic complexity because:

- Every element is examined exactly once.
- No additional array is required.
- All modifications are performed in-place.
- Each swap requires constant time.
- No sorting or repeated searching is required.

---

## Edge Cases

| Input | One Valid Output | Scenario |
|---|---|---|
| `[3,1,2,4]` | `[2,4,3,1]` | Mixed parity |
| `[0]` | `[0]` | Single even element |
| `[1]` | `[1]` | Single odd element |
| `[2,4,6]` | `[2,4,6]` | All even elements |
| `[1,3,5]` | `[1,3,5]` | All odd elements |
| `[1,2]` | `[2,1]` | Minimum input requiring a swap |
| `[2,4,1,3]` | `[2,4,1,3]` | Already partitioned |
| `[1,3,2,4]` | `[2,4,1,3]` | Odd elements followed by even elements |
| `[3,0,5,2]` | `[0,2,5,3]` | Contains zero |
| `[2,2,1,1]` | `[2,2,1,1]` | Duplicate elements |
| `[0,0,0]` | `[0,0,0]` | All zeros |
| `[1,2,3,4,5,6]` | `[2,4,6,1,5,3]` | Alternating parity |

The order of elements within each parity group may differ between valid solutions.

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 286/286 |
| Runtime | 2 ms |
| Runtime Beats | 61.64% |
| Memory Usage | 19.66 MB |
| Memory Beats | 62.67% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| In-Place | Yes |
| Single Pass | Yes |
| Submission Date | December 16, 2026 |
| Submission Time | 11:21 PM |

## Performance Analysis

The submitted solution achieved a runtime of 2 ms and memory usage of 19.66 MB.

The implementation avoids unnecessary list creation by rearranging the elements directly within the original array.

Unlike my earlier array separation approaches, which required additional storage, this solution maintains constant auxiliary space.

Although LeetCode runtime and memory percentiles may vary between submissions, the algorithm achieves optimal theoretical time and auxiliary space complexity.

## Comparison of Possible Approaches

| Approach | Time Complexity | Auxiliary Space | In-Place |
|---|---|---|---|
| Separate even and odd lists | O(n) | O(n) | No |
| Sorting based on parity | O(n log n) worst case | Implementation-dependent | Depends |
| Opposite-direction two pointers | O(n) | O(1) | Yes |
| My forward partitioning approach | O(n) | O(1) | Yes |

I retained my original implementation because it already achieves optimal asymptotic complexity and is simple to understand.

## Comparison With Previously Solved Array Problems

| Problem | Main Technique | Time | Auxiliary Space |
|---|---|---|---|
| #2149 — Rearrange Array Elements by Sign | Separation and alternating placement | O(n) | O(n) |
| #2161 — Partition Array According to Given Pivot | Stable three-way partitioning | O(n) | O(n) |
| #922 — Sort Array By Parity II | In-place two pointers | O(n) | O(1) |
| #75 — Sort Colors | Dutch National Flag Algorithm | O(n) | O(1) |
| #905 — Sort Array By Parity | In-place two-way partitioning | O(n) | O(1) |

This problem demonstrates how a previously learned partitioning technique can be simplified and adapted to different array requirements.

## Mistakes and Observations

I developed the correct algorithm and implementation on my first attempt.

No logical corrections or algorithmic hints were required.

While solving the problem, I recognized that creating separate lists for even and odd elements was unnecessary.

Instead, I reused the pointer-based partitioning concept from Sort Colors.

I also understood that the current pointer does not need special handling in this implementation because swaps occur only with positions that have already been processed or with the current position itself.

The time and auxiliary space complexities were also identified correctly.

## Concepts Used

### Parity Checking

```python
nums[i] % 2 == 0
```

Determines whether the current integer is even.

### Partition Pointer

```python
z = 0
```

Maintains the boundary between processed even and odd elements.

### In-Place Swapping

```python
nums[i], nums[z] = nums[z], nums[i]
```

Exchanges elements directly within the original array without allocating another list.

### Conditional Pointer Movement

```python
z += 1
```

Advances the partition boundary only when an even integer is encountered.

### Two-Way Partitioning

Divides the array into two groups according to a specific condition without requiring complete sorting.

### Loop Invariants

Maintaining correctly classified regions throughout execution ensures that the final array satisfies the problem requirements.

## Key Learnings

- Independently applying previously learned partitioning techniques.
- Solving array rearrangement problems without additional lists.
- Using two pointers to maintain separate array regions.
- Understanding the difference between two-way and three-way partitioning.
- Identifying when a `for` loop is sufficient instead of a `while` loop.
- Performing conditional in-place swaps.
- Maintaining a partition boundary using a pointer.
- Understanding why newly swapped elements do not always require rechecking.
- Achieving linear time and constant auxiliary space simultaneously.
- Correctly analyzing time and space complexities independently.
- Recognizing when further optimization is unnecessary.

## Personal Takeaway

After solving Sort Colors, I wanted to test whether I could independently apply the same partitioning concept to another array problem.

I recognized that Sort Array By Parity only required two groups instead of three, allowing me to simplify the approach.

I maintained a single partition pointer along with the traversal index and moved every even element towards the beginning using swaps.

Unlike my earlier in-place rearrangement attempts, I was able to develop the correct implementation on my first attempt without requiring hints.

This problem helped me understand that learning an algorithm is more valuable when I can independently adapt its underlying logic to another problem.

It also demonstrated my improvement in in-place array manipulation, pointer handling and space optimization.

## Conclusion

I solved Sort Array By Parity using an in-place two-pointer partitioning approach.

The solution achieves `O(n)` time complexity and `O(1)` auxiliary space complexity while modifying the original array directly.

This problem strengthened my understanding of array partitioning, pointer movement, loop invariants and independent algorithm development.