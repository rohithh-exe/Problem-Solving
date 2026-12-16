# LeetCode 75 — Sort Colors

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 75 |
| Difficulty | Medium |
| Language | Python |
| Topics | Arrays, Three Pointers, In-Place Sorting, Partitioning |
| Algorithm | Dutch National Flag Algorithm |
| Status | Accepted |
| Date Solved | December 16, 2026 |
| Problem Link | [Sort Colors](https://leetcode.com/problems/sort-colors/) |

## Problem Statement

Given an array `nums` containing `n` objects colored red, white or blue, sort them in-place so that objects of the same color are adjacent and appear in the order red, white and blue.

The integers `0`, `1` and `2` represent red, white and blue, respectively.

The problem must be solved without using any built-in sorting function.

### Follow-Up

Develop a single-pass algorithm using constant auxiliary space.

## Examples

### Example 1

```python
Input: nums = [2,0,2,1,1,0]
Output: [0,0,1,1,2,2]
```

### Example 2

```python
Input: nums = [2,0,1]
Output: [0,1,2]
```

### Example 3

```python
Input: nums = [2,2,0,0,1,1]
Output: [0,0,1,1,2,2]
```

## Constraints

- `n == nums.length`
- `1 <= n <= 300`
- `nums[i]` is either `0`, `1` or `2`.
- The original array must be modified in-place.

---

## Initial Approach — Three-Pointer Swapping

### Initial Thought Process

After practicing array rearrangement and in-place modification, I wanted to solve this problem without creating additional arrays.

My initial idea was to move every `0` towards the beginning of the array and every `2` towards the end.

The remaining `1` values would naturally occupy the middle positions.

I decided to use three variables:

- `z` — Tracks the next available position for a zero.
- `t` — Tracks the next available position for a two.
- `i` — Tracks the current element being examined.

I initialized `t` to `-1` because Python supports negative indexing, allowing me to access the last element directly.

## Initial Implementation

```python
nums = [2,0,2,1,1,0]
z = 0
t = -1

for i in range(len(nums)):
    if nums[i] == 0:
        nums[z], nums[i] = nums[i], nums[z]
        z += 1
    elif nums[i] == 2:
        nums[t], nums[i] = nums[i], nums[t]
        t -= 1

print(nums)
```

## Problems With the Initial Approach

My initial three-pointer idea was correct, but the traversal and pointer movement were not handled properly.

### 1. Processing Elements That Were Already Arranged

The `for` loop continued traversing the entire array even after some elements had been moved to their final positions.

This caused previously arranged elements to be processed again.

For the sample input:

```python
nums = [2,0,2,1,1,0]
```

My implementation produced:

```python
[0,0,2,2,1,1]
```

Expected output:

```python
[0,0,1,1,2,2]
```

### 2. Skipping Newly Swapped Elements

Consider the following array:

```python
nums = [2,0,2,1,1,0]
```

When the first `2` is swapped with the last element, the array becomes:

```python
[0,0,2,1,1,2]
```

The newly received `0` at index `0` still needs to be processed.

However, the `for` loop automatically advances to index `1`, skipping the newly received element.

### 3. Incorrect Loop Termination

The original loop did not consider the shrinking unprocessed region.

Once elements are placed at the end of the array, the traversal boundary must move accordingly.

I understood that the current pointer should stop when it crosses the last unprocessed position.

### 4. Limited Control Over Pointer Movement

A `for` loop automatically advances its iteration variable.

In this problem, the current pointer must sometimes remain at the same position after a swap.

With guidance, I understood that a `while` loop would provide better control over the movement of all three pointers.

---

## Final Approach — Dutch National Flag Algorithm

### Thought Process

I retained my original idea of moving zeros towards the beginning and twos towards the end.

Instead of traversing the entire array using a `for` loop, I used a `while` loop that processes only the remaining unclassified elements.

I also adjusted the pointer movement according to the value of the current element.

The resulting technique is known as the Dutch National Flag Algorithm.

## Understanding the Three Pointers

| Pointer | Initial Value | Purpose |
|---|---:|---|
| `z` | 0 | Next position for a zero |
| `i` | 0 | Current unprocessed element |
| `t` | -1 | Next position for a two using negative indexing |

The actual positive index represented by `t` is:

```python
len(nums) + t
```

For an array of length six:

| Negative Index | Positive Index |
|---:|---:|
| -1 | 5 |
| -2 | 4 |
| -3 | 3 |
| -4 | 2 |
| -5 | 1 |
| -6 | 0 |

## Understanding the Loop Condition

```python
while i <= len(nums) + t:
```

The expression `len(nums) + t` represents the last unprocessed index.

The loop continues as long as `i` has not crossed that position.

Once `i` becomes greater than the last unprocessed index, every element has been classified and the algorithm terminates.

## Understanding the Three Cases

### Case 1 — Current Element Is Zero

```python
if nums[i] == 0:
    nums[z], nums[i] = nums[i], nums[z]
    z += 1
    i += 1
```

The current zero is swapped into its correct region.

Both pointers advance because:

- The zero has been placed correctly.
- The value received from index `z` is either a previously classified one or the same zero when `z == i`.

### Case 2 — Current Element Is Two

```python
elif nums[i] == 2:
    nums[t], nums[i] = nums[i], nums[t]
    t -= 1
```

The current two is swapped towards the end.

Only `t` is decremented.

The pointer `i` remains unchanged because the element received from the end belongs to the unprocessed region and could be a zero, one or two.

It must be examined during the next iteration.

### Case 3 — Current Element Is One

```python
else:
    i += 1
```

No swapping is required.

The current element already belongs to the middle region, so the current pointer advances.

## Pointer Movement Summary

| Current Element | Operation | Pointer Updates |
|---:|---|---|
| 0 | Swap with `nums[z]` | `z += 1`, `i += 1` |
| 1 | No swapping | `i += 1` |
| 2 | Swap with `nums[t]` | `t -= 1` |

## Algorithm

1. Initialize `z = 0`, `t = -1` and `i = 0`.
2. Continue while `i <= len(nums) + t`.
3. If the current element is zero:
   - Swap it with the element at index `z`.
   - Increment `z` and `i`.
4. Otherwise, if the current element is two:
   - Swap it with the element at index `t`.
   - Decrement `t`.
   - Do not increment `i`.
5. Otherwise, increment `i`.
6. Continue until the entire unprocessed region is exhausted.
7. The original array is now sorted.

## Python Solution

```python
class Solution:
    def sortColors(self, nums: list[int]) -> None:
        z = 0
        t = -1
        i = 0

        while i <= len(nums) + t:
            if nums[i] == 0:
                nums[z], nums[i] = nums[i], nums[z]
                z += 1
                i += 1
            elif nums[i] == 2:
                nums[t], nums[i] = nums[i], nums[t]
                t -= 1
            else:
                i += 1
```

The function modifies the original array directly, so a return statement is not required.

---

## Complete Dry Run

### Input

```python
nums = [2,0,2,1,1,0]
```

### Initialization

```python
z = 0
t = -1
i = 0
len(nums) = 6
```

```text
Positive index:   0   1   2   3   4   5
Array:           [2,  0,  2,  1,  1,  0]
Negative index:  -6  -5  -4  -3  -2  -1
                  ^                   ^
                 z,i                  t
```

### Iteration 1

**Current state**

```python
nums = [2,0,2,1,1,0]
z = 0
t = -1
i = 0
```

**Evaluate the while condition**

```text
i <= len(nums) + t
0 <= 6 + (-1)
0 <= 5
True
```

The loop executes.

**Evaluate the first condition**

```text
nums[i] == 0
nums[0] == 0
2 == 0
False
```

**Evaluate the second condition**

```text
nums[i] == 2
nums[0] == 2
2 == 2
True
```

Execute:

```python
nums[t], nums[i] = nums[i], nums[t]
```

Substitute the pointer values:

```python
nums[-1], nums[0] = nums[0], nums[-1]
```

The values being swapped are `2` and `0`.

```text
Before: [2,0,2,1,1,0]
         ^         ^
         +---------+

After:  [0,0,2,1,1,2]
```

Update the pointer:

```text
t -= 1
t = -1 - 1
t = -2
```

The values of `z` and `i` remain unchanged.

The `else` block is skipped because the `elif` condition was true.

**State after iteration 1**

```python
nums = [0,0,2,1,1,2]
z = 0
t = -2
i = 0
```

The last element is now correctly positioned.

---

### Iteration 2

**Current state**

```python
nums = [0,0,2,1,1,2]
z = 0
t = -2
i = 0
```

**Evaluate the while condition**

```text
i <= len(nums) + t
0 <= 6 + (-2)
0 <= 4
True
```

**Evaluate the first condition**

```text
nums[i] == 0
nums[0] == 0
0 == 0
True
```

The `elif` and `else` conditions are skipped.

Execute:

```python
nums[z], nums[i] = nums[i], nums[z]
```

Substitute the pointer values:

```python
nums[0], nums[0] = nums[0], nums[0]
```

Both pointers refer to the same index, so this is a self-swap.

```text
Before: [0,0,2,1,1,2]
After:  [0,0,2,1,1,2]
```

Update the pointers:

```text
z += 1
z = 0 + 1
z = 1

i += 1
i = 0 + 1
i = 1
```

The value of `t` remains unchanged.

**State after iteration 2**

```python
nums = [0,0,2,1,1,2]
z = 1
t = -2
i = 1
```

The first zero is now classified.

---

### Iteration 3

**Current state**

```python
nums = [0,0,2,1,1,2]
z = 1
t = -2
i = 1
```

**Evaluate the while condition**

```text
i <= len(nums) + t
1 <= 6 + (-2)
1 <= 4
True
```

**Evaluate the first condition**

```text
nums[i] == 0
nums[1] == 0
0 == 0
True
```

The remaining conditions are skipped.

Execute:

```python
nums[z], nums[i] = nums[i], nums[z]
```

Substitute the pointer values:

```python
nums[1], nums[1] = nums[1], nums[1]
```

Another self-swap occurs.

```text
Before: [0,0,2,1,1,2]
After:  [0,0,2,1,1,2]
```

Update the pointers:

```text
z += 1
z = 1 + 1
z = 2

i += 1
i = 1 + 1
i = 2
```

**State after iteration 3**

```python
nums = [0,0,2,1,1,2]
z = 2
t = -2
i = 2
```

Both zeros are now correctly positioned.

---

### Iteration 4

**Current state**

```python
nums = [0,0,2,1,1,2]
z = 2
t = -2
i = 2
```

**Evaluate the while condition**

```text
i <= len(nums) + t
2 <= 6 + (-2)
2 <= 4
True
```

**Evaluate the first condition**

```text
nums[i] == 0
nums[2] == 0
2 == 0
False
```

**Evaluate the second condition**

```text
nums[i] == 2
nums[2] == 2
2 == 2
True
```

Execute:

```python
nums[t], nums[i] = nums[i], nums[t]
```

Substitute the pointer values:

```python
nums[-2], nums[2] = nums[2], nums[-2]
```

Negative index `-2` represents positive index `4`.

Therefore, the values at indices `2` and `4` are swapped.

```text
Before: [0,0,2,1,1,2]
             ^   ^
             +---+

After:  [0,0,1,1,2,2]
```

Update the pointer:

```text
t -= 1
t = -2 - 1
t = -3
```

The pointers `z` and `i` remain unchanged.

The `else` block is skipped.

**State after iteration 4**

```python
nums = [0,0,1,1,2,2]
z = 2
t = -3
i = 2
```

Although the array now appears sorted, the remaining unprocessed elements must still be classified.

---

### Iteration 5

**Current state**

```python
nums = [0,0,1,1,2,2]
z = 2
t = -3
i = 2
```

**Evaluate the while condition**

```text
i <= len(nums) + t
2 <= 6 + (-3)
2 <= 3
True
```

**Evaluate the first condition**

```text
nums[i] == 0
nums[2] == 0
1 == 0
False
```

**Evaluate the second condition**

```text
nums[i] == 2
nums[2] == 2
1 == 2
False
```

Since both conditions are false, the `else` block executes.

```python
i += 1
```

Update the pointer:

```text
i = 2 + 1
i = 3
```

No swapping occurs.

**State after iteration 5**

```python
nums = [0,0,1,1,2,2]
z = 2
t = -3
i = 3
```

The first one has been classified.

---

### Iteration 6

**Current state**

```python
nums = [0,0,1,1,2,2]
z = 2
t = -3
i = 3
```

**Evaluate the while condition**

```text
i <= len(nums) + t
3 <= 6 + (-3)
3 <= 3
True
```

**Evaluate the first condition**

```text
nums[i] == 0
nums[3] == 0
1 == 0
False
```

**Evaluate the second condition**

```text
nums[i] == 2
nums[3] == 2
1 == 2
False
```

Execute the `else` block:

```python
i += 1
```

Update the pointer:

```text
i = 3 + 1
i = 4
```

No swapping occurs.

**State after iteration 6**

```python
nums = [0,0,1,1,2,2]
z = 2
t = -3
i = 4
```

Both ones are now classified.

---

### Final Condition Check — Loop Termination

```text
i <= len(nums) + t
4 <= 6 + (-3)
4 <= 3
False
```

The loop terminates immediately.

No additional `if`, `elif` or `else` conditions are evaluated.

### Final Output

```python
[0,0,1,1,2,2]
```

## Complete Execution Table

| Iteration | `z` Before | `i` Before | `t` Before | While Condition | Current Value | Action | `z` After | `i` After | `t` After |
|---:|---:|---:|---:|---|---:|---|---:|---:|---:|
| 1 | 0 | 0 | -1 | `0 <= 5` True | 2 | Swap indices 0 and 5 | 0 | 0 | -2 |
| 2 | 0 | 0 | -2 | `0 <= 4` True | 0 | Swap indices 0 and 0 | 1 | 1 | -2 |
| 3 | 1 | 1 | -2 | `1 <= 4` True | 0 | Swap indices 1 and 1 | 2 | 2 | -2 |
| 4 | 2 | 2 | -2 | `2 <= 4` True | 2 | Swap indices 2 and 4 | 2 | 2 | -3 |
| 5 | 2 | 2 | -3 | `2 <= 3` True | 1 | Advance `i` | 2 | 3 | -3 |
| 6 | 2 | 3 | -3 | `3 <= 3` True | 1 | Advance `i` | 2 | 4 | -3 |
| End | 2 | 4 | -3 | `4 <= 3` False | — | Terminate | 2 | 4 | -3 |

## Array Transformation Table

| Stage | Array | Unprocessed Elements |
|---|---|---|
| Initial | `[2,0,2,1,1,0]` | 6 |
| Iteration 1 | `[0,0,2,1,1,2]` | 5 |
| Iteration 2 | `[0,0,2,1,1,2]` | 4 |
| Iteration 3 | `[0,0,2,1,1,2]` | 3 |
| Iteration 4 | `[0,0,1,1,2,2]` | 2 |
| Iteration 5 | `[0,0,1,1,2,2]` | 1 |
| Iteration 6 | `[0,0,1,1,2,2]` | 0 |

---

## Visual Representation of the Algorithm

The three pointers divide the array into four regions.

```text
+------------+------------+---------------+------------+
|   Zeros    |    Ones    |  Unprocessed  |    Twos    |
+------------+------------+---------------+------------+
             ^            ^               ^
             z            i           n + t + 1
```

The regions are:

| Region | Index Range | Contents |
|---|---|---|
| First region | `0` to `z - 1` | All zeros |
| Second region | `z` to `i - 1` | All ones |
| Third region | `i` to `len(nums) + t` | Unprocessed elements |
| Fourth region | `len(nums) + t + 1` to `n - 1` | All twos |

During every iteration, one element is removed from the unprocessed region.

Eventually, this region becomes empty.

```text
Initial:
[ Unprocessed elements                  ]

During execution:
[ Zeros ][ Ones ][ Unprocessed ][ Twos ]

After completion:
[ Zeros ][      Ones       ][   Twos   ]
```

## Why the Algorithm Works

### Initialization

Initially:

```python
z = 0
i = 0
t = -1
```

The zero, one and two regions are empty.

The entire array belongs to the unprocessed region.

### Maintaining the Regions

If the current element is zero, swapping it with index `z` extends the zero region.

If the current element is one, advancing `i` extends the one region.

If the current element is two, swapping it with index `t` extends the two region.

Every operation maintains the existing classified regions.

### Termination

When:

```python
i > len(nums) + t
```

the unprocessed region becomes empty.

At that point, all zeros appear first, followed by all ones and then all twos.

Because the algorithm only swaps existing elements, no values are added, removed or lost.

Therefore, the original array is sorted correctly.

---

## Complexity Analysis

Let `n` represent the length of the input array.

### Time Complexity

During each iteration, exactly one of the following occurs:

- `i` increases by one.
- `t` decreases by one.

The size of the unprocessed region is:

```text
Unprocessed size = (n + t) - i + 1
```

Initially:

```text
Unprocessed size = (n - 1) - 0 + 1
                 = n
```

When `i` increases, the unprocessed size decreases by one.

When `t` decreases, the unprocessed size also decreases by one.

Therefore, the loop executes exactly `n` times.

| Operation | Complexity |
|---|---|
| Pointer initialization | O(1) |
| Condition checking | O(1) per iteration |
| Element swapping | O(1) per swap |
| Pointer updates | O(1) per iteration |
| Total iterations | n |

```text
O(n × 1)
= O(n)
```

**Final Time Complexity: O(n)**

### Why Rechecking Elements Does Not Increase Complexity

When a two is swapped to the end, the current pointer does not advance.

However, the right boundary moves one position towards the beginning.

This still decreases the size of the unprocessed region.

Therefore, rechecking the current index does not result in quadratic time complexity.

### Space Complexity

The algorithm uses three pointer variables:

```python
z = 0
t = -1
i = 0
```

No additional lists, dictionaries, sets or recursive calls are required.

Swapping modifies the original array directly.

```text
O(1) + O(1) + O(1)
= O(1)
```

**Final Auxiliary Space Complexity: O(1)**

### Best, Average and Worst Cases

| Case | Time Complexity | Auxiliary Space |
|---|---|---|
| Best case | O(n) | O(1) |
| Average case | O(n) | O(1) |
| Worst case | O(n) | O(1) |

Even when the array is already sorted, every element must be classified.

## Optimality

The solution achieves optimal asymptotic complexity because:

- Every element must be considered to guarantee the array is sorted.
- The original array is modified directly.
- Only constant additional memory is required.
- No built-in sorting function is used.
- The unprocessed region is traversed in a single pass.

The solution also satisfies the follow-up requirement.

---

## Edge Cases

| Input | Expected Output | Scenario |
|---|---|---|
| `[2,0,2,1,1,0]` | `[0,0,1,1,2,2]` | Mixed elements |
| `[2,0,1]` | `[0,1,2]` | All three values |
| `[0]` | `[0]` | Single zero |
| `[1]` | `[1]` | Single one |
| `[2]` | `[2]` | Single two |
| `[0,0,0]` | `[0,0,0]` | Only zeros |
| `[1,1,1]` | `[1,1,1]` | Only ones |
| `[2,2,2]` | `[2,2,2]` | Only twos |
| `[2,1,0]` | `[0,1,2]` | Reverse order |
| `[0,0,1,1,2,2]` | `[0,0,1,1,2,2]` | Already sorted |
| `[2,2,0,0]` | `[0,0,2,2]` | No ones |
| `[1,2,1,2]` | `[1,1,2,2]` | No zeros |
| `[1,0,1,0]` | `[0,0,1,1]` | No twos |

## Additional Dry Run — All Elements Are Two

```python
nums = [2,2,2]
z = 0
i = 0
t = -1
```

| Iteration | While Condition | Current Element | Operation | `i` After | `t` After |
|---:|---|---:|---|---:|---:|
| 1 | `0 <= 2` True | 2 | Swap indices 0 and 2 | 0 | -2 |
| 2 | `0 <= 1` True | 2 | Swap indices 0 and 1 | 0 | -3 |
| 3 | `0 <= 0` True | 2 | Swap indices 0 and 0 | 0 | -4 |
| End | `0 <= -1` False | — | Terminate | 0 | -4 |

Final output:

```python
[2,2,2]
```

This example demonstrates that the algorithm terminates correctly even when `i` never increases.

The decreasing right boundary guarantees termination.

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 90/90 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 19.05 MB |
| Memory Beats | 83.79% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| In-Place | Yes |
| Single Pass | Yes |
| Submission Date | December 16, 2026 |
| Submission Time | 10:56 PM |

## Performance Analysis

The accepted solution recorded a runtime of 0 ms and memory usage of 19.05 MB.

Unlike my initial implementation, the final approach avoids processing elements that have already been classified.

It also eliminates the need for additional arrays and repeated searches.

The recorded runtime demonstrates good practical performance for this particular submission, while the complexity analysis establishes its theoretical efficiency.

LeetCode runtime measurements may vary between submissions.

## Comparison of Possible Approaches

| Approach | Time Complexity | Auxiliary Space | Single Pass | Status |
|---|---|---|---|---|
| Built-in sorting | O(n log n) worst case | Implementation-dependent | No | Not permitted |
| Separate lists | O(n) | O(n) | No | Possible alternative |
| Counting and overwriting | O(n) | O(1) | No | Possible alternative |
| Initial three-pointer attempt | O(n) | O(1) | Yes | Incorrect |
| Dutch National Flag Algorithm | O(n) | O(1) | Yes | Accepted |

A counting-based solution could count the number of zeros, ones and twos before overwriting the array.

However, this would require separate counting and reconstruction passes.

The Dutch National Flag Algorithm satisfies the single-pass follow-up requirement while maintaining constant auxiliary space.

## Concepts Used

### Three Pointers

Multiple pointers allow different regions of an array to be maintained simultaneously.

### Negative Indexing

```python
t = -1
```

Python supports accessing elements from the end of an array using negative indices.

### Dynamic Loop Boundaries

```python
while i <= len(nums) + t:
```

The traversal boundary changes as elements are placed in their correct positions.

### In-Place Swapping

```python
nums[z], nums[i] = nums[i], nums[z]
```

Elements can be exchanged without allocating another array.

### Conditional Pointer Movement

Pointers do not always need to advance after every operation.

Their movement depends on whether the current element has been completely classified.

### Three-Way Partitioning

The array is divided into three final groups based on element values while maintaining an additional unprocessed region during execution.

## Comparison With Previously Solved Array Problems

| Problem | Main Concept |
|---|---|
| #283 — Move Zeroes | In-place rearrangement |
| #2149 — Rearrange Array Elements by Sign | Array separation and alternating placement |
| #2161 — Partition Array According to Given Pivot | Stable three-way partitioning |
| #922 — Sort Array By Parity II | In-place two pointers |
| #75 — Sort Colors | In-place three-way partitioning |

Unlike my earlier array separation solutions, this problem allowed me to maintain multiple groups directly within the original array.

It also helped me progress from using additional lists to solving array partitioning problems with constant auxiliary space.

## Key Learnings

- Developing a three-pointer approach independently.
- Understanding the Dutch National Flag Algorithm.
- Performing three-way partitioning in-place.
- Using negative indexing to access elements from the end.
- Controlling pointer movement using a `while` loop.
- Understanding why newly swapped elements must sometimes be rechecked.
- Maintaining a dynamically shrinking unprocessed region.
- Preventing already classified elements from being processed again.
- Understanding loop termination and boundary conditions.
- Analyzing time complexity when different pointers move conditionally.
- Achieving linear time and constant auxiliary space simultaneously.
- Solving Medium-level array problems without dictionaries or additional arrays.

## Personal Takeaway

My initial objective was to solve this problem in-place using fundamental array operations.

I independently developed the idea of moving zeros towards the beginning and twos towards the end using three pointers.

However, my initial implementation used a `for` loop that continued processing already arranged elements and skipped newly swapped values.

With guidance, I understood how to control the loop boundary and adjust the pointer movement using a `while` loop.

I then implemented the corrected solution using my original variable names and swapping logic.

This problem helped me understand that developing the correct algorithmic idea is only one part of problem-solving. Correct pointer movement, loop conditions and termination are equally important.

I also learned that a pointer does not always need to advance after a swap, provided the unprocessed region continues shrinking.

The final solution achieved optimal time and auxiliary space complexity and passed all submission test cases.

## Conclusion

I solved Sort Colors using the Dutch National Flag Algorithm with three pointers.

The solution sorts the original array in a single pass without using built-in sorting functions or additional arrays.

It achieves `O(n)` time complexity and `O(1)` auxiliary space complexity.

This problem strengthened my understanding of array manipulation, in-place partitioning, pointer control, loop invariants and algorithm optimization.