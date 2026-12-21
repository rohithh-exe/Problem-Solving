# LeetCode 167 — Two Sum II: Input Array Is Sorted

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 167 |
| Difficulty | Medium |
| Language | Python |
| Topics | Arrays, Two Pointers, Binary Search |
| Approach | Opposite-Direction Two Pointers |
| Status | Accepted |
| Date Solved | December 21, 2026 |
| Problem Link | [Two Sum II — Input Array Is Sorted](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) |

## Problem Statement

Given a 1-indexed integer array `numbers` sorted in non-decreasing order, find two distinct elements whose sum equals a given integer `target`.

Return the indices of these two elements using 1-based indexing.

The returned indices must satisfy the following conditions:

- The first index must be smaller than the second index.
- The same element cannot be used twice.
- Exactly one valid solution exists.
- The solution must use constant auxiliary space.

## Examples

### Example 1

```python
Input: numbers = [2,7,11,15], target = 9
Output: [1,2]
```

Explanation:

```text
2 + 7 = 9

Index of 2 = 0
Index of 7 = 1

After converting to 1-based indexing:

[1,2]
```

### Example 2

```python
Input: numbers = [2,3,4], target = 6
Output: [1,3]
```

### Example 3

```python
Input: numbers = [-1,0], target = -1
Output: [1,2]
```

## Constraints

- `2 <= numbers.length <= 30000`
- `-1000 <= numbers[i] <= 1000`
- `-1000 <= target <= 1000`
- The array is sorted in non-decreasing order.
- Exactly one valid solution exists.

---

## Initial Approach — Two-Pointer Traversal

### Initial Thought Process

After practicing opposite-direction two pointers in Squares of a Sorted Array, I recognized that the sorted nature of the input could be used to solve this problem without nested loops or additional data structures.

I independently decided to initialize two pointers at opposite ends of the array.

```python
left = 0
right = len(numbers) - 1
```

My initial idea was to eliminate elements that were greater than the target and adjust the left pointer when the sum was smaller than the target.

I attempted to implement this logic using a backward `for` loop.

## Initial Implementation

```python
numbers = [2,7,11,15]
target = 9
n = len(numbers)

left = 0
right = n - 1

for i in range(len(numbers)-1,0,-1):
    if numbers[i] > target:
        right -= 1
    elif numbers[i] + numbers[left] < target:
        left += 1

if numbers[left] + numbers[right] == target:
    print(left,right)
```

My initial approach correctly identified that the problem could be solved using two pointers.

However, the conditions controlling pointer movement were incomplete.

## Dry Run of My Initial Implementation

### Input

```python
numbers = [2,7,11,15]
target = 9
```

Initialization:

```python
n = 4
left = 0
right = 3
```

| `i` | Current Value | First Condition | Second Condition | Action | `left` | `right` |
|---:|---:|---|---|---|---:|---:|
| 3 | 15 | `15 > 9` True | Skipped | Decrement right | 0 | 2 |
| 2 | 11 | `11 > 9` True | Skipped | Decrement right | 0 | 1 |
| 1 | 7 | `7 > 9` False | `7 + 2 < 9` False | No change | 0 | 1 |

After the loop:

```python
numbers[left] + numbers[right] == target
```

Substituting the values:

```text
numbers[0] + numbers[1] == 9

2 + 7 == 9

True
```

The initial implementation prints:

```python
0 1
```

Although the correct pair is identified for this particular example, the required output uses 1-based indexing.

The initial implementation also fails to identify the correct pair for certain other valid inputs.

---

## Problems With the Initial Approach

### 1. Comparing Individual Elements With the Target

My initial condition was:

```python
if numbers[i] > target:
```

This condition assumes that a number greater than the target cannot contribute to the solution.

However, the array can contain negative numbers.

Consider:

```python
numbers = [-5,2,8]
target = 3
```

The correct pair is:

```text
-5 + 8 = 3
```

Even though `8 > 3`, the value `8` is required to obtain the target.

Therefore, individual elements cannot be eliminated solely because they are greater than the target.

Pointer movement must depend on the sum of both selected elements.

### 2. Maintaining an Unnecessary Traversal Variable

My initial implementation used:

```python
for i in range(len(numbers)-1,0,-1):
```

Along with:

```python
left = 0
right = n - 1
```

This introduces three index variables.

The loop variable `i` moves automatically, while `left` and `right` move conditionally.

Consequently, `i` and `right` may refer to different positions.

The comparison should directly use:

```python
numbers[left] + numbers[right]
```

This removes the need for an additional traversal index.

### 3. Incorrect Conditions for Pointer Movement

The initial implementation did not directly handle all three possible relationships between the current sum and the target.

The required cases are:

```text
Current sum == target
Current sum < target
Current sum > target
```

Each case requires a different action.

### 4. Checking the Answer Only After the Loop

My initial implementation checked whether the correct pair had been found only after completing the traversal.

```python
if numbers[left] + numbers[right] == target:
    print(left,right)
```

The correct pair could be encountered before the traversal finishes.

The equality condition should therefore be evaluated during every iteration.

Once the required sum is found, the function can return immediately.

### 5. Using Zero-Based Indices

Python arrays use zero-based indexing.

However, this problem requires 1-based indices.

Therefore:

```python
return [left + 1, right + 1]
```

Both indices must be incremented before returning the result.

### 6. Choosing the Correct Loop Structure

A backward `for` loop follows a predetermined sequence of indices.

In this problem, the left or right pointer must move depending on the current sum.

A `while` loop provides direct control over both pointers.

```python
while left < right:
```

This also ensures that the same element is never used twice.

---

## Final Approach — Opposite-Direction Two Pointers

The solution uses the sorted nature of the input array to eliminate impossible pairs efficiently.

The left pointer starts at the smallest element.

The right pointer starts at the largest element.

During every iteration, the sum of the two selected elements is calculated.

Depending on how this sum compares with the target, one pointer moves towards the other.

This avoids repeatedly examining every possible pair.

## Variables Used

| Variable | Initial Value | Purpose |
|---|---|---|
| `left` | 0 | Points to the first remaining candidate |
| `right` | `len(numbers) - 1` | Points to the last remaining candidate |
| `total` | Calculated during each iteration | Stores the sum of the selected elements |
| `target` | Given input | Required sum |

## Understanding the Three Cases

### Case 1 — Sum Equals the Target

```python
if total == target:
    return [left + 1, right + 1]
```

The required pair has been found.

Both indices are converted to 1-based indexing and returned immediately.

### Case 2 — Sum Is Smaller Than the Target

```python
elif total < target:
    left += 1
```

The current sum needs to increase.

Because the array is sorted, moving the left pointer towards the right selects an element that is greater than or equal to the previous left element.

This allows the algorithm to search for a larger sum.

### Case 3 — Sum Is Greater Than the Target

```python
else:
    right -= 1
```

The current sum needs to decrease.

Moving the right pointer towards the left selects an element that is smaller than or equal to the previous right element.

This allows the algorithm to search for a smaller sum.

## Pointer Movement Summary

| Condition | Required Action | Pointer Movement |
|---|---|---|
| `total == target` | Return the answer | No movement |
| `total < target` | Search for a larger sum | `left += 1` |
| `total > target` | Search for a smaller sum | `right -= 1` |

## Algorithm

1. Initialize `left = 0`.
2. Initialize `right = len(numbers) - 1`.
3. Continue while `left < right`.
4. Calculate `total = numbers[left] + numbers[right]`.
5. If `total == target`, return the two indices after converting them to 1-based indexing.
6. If `total < target`, increment the left pointer.
7. Otherwise, decrement the right pointer.
8. Repeat until the required pair is found.

## Python Solution

```python
class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left = 0
        right = len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left + 1, right + 1]

            elif total < target:
                left += 1

            else:
                right -= 1
```

The problem guarantees that exactly one valid solution exists, so the correct pair will be returned before the pointers cross.

---

## Complete Step-by-Step Dry Run

### Input

```python
numbers = [2,7,11,15]
target = 9
```

### Initialization

```python
left = 0
right = len(numbers) - 1
```

Substitute the array length:

```text
left = 0
right = 4 - 1
right = 3
```

Initial pointer positions:

```text
Index:     0    1    2    3
Array:    [2,   7,  11,  15]
           ^              ^
          left           right
```

### Iteration 1

**Current state:**

```python
left = 0
right = 3
```

**Evaluate the while condition:**

```text
left < right

0 < 3

True
```

Calculate the current sum:

```python
total = numbers[left] + numbers[right]
```

Substitute the values:

```text
total = numbers[0] + numbers[3]

total = 2 + 15

total = 17
```

**Evaluate the first condition:**

```text
total == target

17 == 9

False
```

**Evaluate the second condition:**

```text
total < target

17 < 9

False
```

Both conditions are false, so the `else` block executes.

```python
right -= 1
```

Update the pointer:

```text
right = 3 - 1

right = 2
```

The left pointer remains unchanged.

**State after iteration 1:**

```python
left = 0
right = 2
```

```text
Index:     0    1    2    3
Array:    [2,   7,  11,  15]
           ^         ^
          left      right
```

The element `15` has been eliminated from consideration because pairing it with the smallest remaining element already produces a sum greater than the target.

---

### Iteration 2

**Current state:**

```python
left = 0
right = 2
```

**Evaluate the while condition:**

```text
left < right

0 < 2

True
```

Calculate the current sum:

```text
total = numbers[left] + numbers[right]

total = numbers[0] + numbers[2]

total = 2 + 11

total = 13
```

**Evaluate the first condition:**

```text
total == target

13 == 9

False
```

**Evaluate the second condition:**

```text
total < target

13 < 9

False
```

The `else` block executes.

```python
right -= 1
```

Update the pointer:

```text
right = 2 - 1

right = 1
```

The left pointer remains unchanged.

**State after iteration 2:**

```python
left = 0
right = 1
```

```text
Index:     0    1    2    3
Array:    [2,   7,  11,  15]
           ^    ^
          left right
```

The element `11` has also been eliminated.

---

### Iteration 3

**Current state:**

```python
left = 0
right = 1
```

**Evaluate the while condition:**

```text
left < right

0 < 1

True
```

Calculate the current sum:

```text
total = numbers[left] + numbers[right]

total = numbers[0] + numbers[1]

total = 2 + 7

total = 9
```

**Evaluate the first condition:**

```text
total == target

9 == 9

True
```

The correct pair has been found.

Execute:

```python
return [left + 1, right + 1]
```

Substitute the pointer values:

```text
return [0 + 1, 1 + 1]

return [1,2]
```

The `elif` and `else` blocks are skipped.

The function terminates immediately.

### Final Output

```python
[1,2]
```

The elements at these 1-based positions are `2` and `7`.

```text
2 + 7 = 9
```

## Complete Execution Table

| Iteration | `left` | `right` | Left Value | Right Value | `total` | Comparison | Action |
|---:|---:|---:|---:|---:|---:|---|---|
| 1 | 0 | 3 | 2 | 15 | 17 | `17 > 9` | `right -= 1` |
| 2 | 0 | 2 | 2 | 11 | 13 | `13 > 9` | `right -= 1` |
| 3 | 0 | 1 | 2 | 7 | 9 | `9 == 9` | Return `[1,2]` |

---

## Visual Representation

```text
Target = 9

Step 1:

[2, 7, 11, 15]
 ^          ^
 L          R

2 + 15 = 17

17 > 9
Move right pointer left.

--------------------------

Step 2:

[2, 7, 11, 15]
 ^      ^
 L      R

2 + 11 = 13

13 > 9
Move right pointer left.

--------------------------

Step 3:

[2, 7, 11, 15]
 ^  ^
 L  R

2 + 7 = 9

9 == 9

Answer found.

Zero-based indices: [0,1]
One-based indices:  [1,2]
```

## Understanding Why the Sorted Array Matters

Consider:

```python
numbers = [1,2,4,7,11]
target = 9
```

Initially:

```text
1 + 11 = 12
```

The sum is greater than the target.

Since `1` is the smallest remaining value, pairing `11` with any other remaining element would produce a sum greater than or equal to `12`.

Therefore, `11` cannot participate in the required pair.

It can safely be eliminated.

After decrementing the right pointer:

```text
1 + 7 = 8
```

The sum is smaller than the target.

Since `7` is the largest remaining value, pairing `1` with any smaller remaining element would produce a sum less than or equal to `8`.

Therefore, `1` cannot participate in the required pair.

It can safely be eliminated.

After incrementing the left pointer:

```text
2 + 7 = 9
```

The required pair is found.

This reasoning is possible because the array is sorted.

For an unsorted array, moving a pointer would not guarantee that the selected value becomes larger or smaller.

---

## Additional Dry Run — Both Pointers Move

### Input

```python
numbers = [1,2,4,7,11]
target = 9
```

### Initialization

```python
left = 0
right = 4
```

| Iteration | `left` | `right` | Calculation | Sum | Condition | Action |
|---:|---:|---:|---|---:|---|---|
| 1 | 0 | 4 | `1 + 11` | 12 | Greater than target | `right -= 1` |
| 2 | 0 | 3 | `1 + 7` | 8 | Smaller than target | `left += 1` |
| 3 | 1 | 3 | `2 + 7` | 9 | Equal to target | Return `[2,4]` |

Final output:

```python
[2,4]
```

This example demonstrates how both pointers can move independently according to the current sum.

## Additional Dry Run — Negative Numbers

### Input

```python
numbers = [-5,2,8]
target = 3
```

Initialization:

```python
left = 0
right = 2
```

Calculate:

```text
total = -5 + 8

total = 3
```

Condition:

```text
3 == 3

True
```

Return:

```python
[1,3]
```

This example demonstrates why the combined sum must be compared with the target instead of comparing individual values.

## Additional Dry Run — Duplicate Elements

### Input

```python
numbers = [1,1,3,5]
target = 2
```

| `left` | `right` | Calculation | Sum | Action |
|---:|---:|---|---:|---|
| 0 | 3 | `1 + 5` | 6 | Decrement right |
| 0 | 2 | `1 + 3` | 4 | Decrement right |
| 0 | 1 | `1 + 1` | 2 | Return `[1,2]` |

Final output:

```python
[1,2]
```

Although both selected elements have the same value, they occupy different indices and are therefore valid.

---

## Understanding the Loop Condition

```python
while left < right:
```

This condition ensures that the pointers always refer to two different elements.

If:

```python
left == right
```

both pointers would refer to the same element, which is not allowed.

Unlike a fixed traversal loop, the `while` loop allows either pointer to move independently.

The search region becomes smaller during every unsuccessful iteration.

```text
Initial:

[ Entire search region ]
 ^                     ^
 L                     R

During execution:

[Excluded][Candidates][Excluded]
           ^        ^
           L        R
```

## Correctness of the Algorithm

### Initialization

Initially, the search region contains every element in the original array.

The guaranteed valid pair must therefore be inside this region.

### Eliminating the Left Element

Suppose:

```text
numbers[left] + numbers[right] < target
```

Since `numbers[right]` is the largest remaining element, pairing `numbers[left]` with any other remaining element cannot produce a larger sum.

Therefore, no remaining pair containing the current left element can reach the target.

Incrementing `left` cannot eliminate the valid solution.

### Eliminating the Right Element

Suppose:

```text
numbers[left] + numbers[right] > target
```

Since `numbers[left]` is the smallest remaining element, pairing `numbers[right]` with any other remaining element cannot produce a smaller sum.

Therefore, no remaining pair containing the current right element can reach the target.

Decrementing `right` cannot eliminate the valid solution.

### Finding the Correct Pair

When:

```text
numbers[left] + numbers[right] == target
```

the selected elements satisfy the problem requirements.

The indices are distinct because the loop condition guarantees `left < right`.

### Termination

Every unsuccessful iteration removes one candidate from the search region.

Because the problem guarantees a valid solution and the algorithm never eliminates that solution, the required pair will eventually be found.

Therefore, the algorithm returns the correct indices.

---

## Complexity Analysis

Let `n` represent the number of elements in `numbers`.

### Time Complexity

Initially:

```python
left = 0
right = n - 1
```

The initial distance between the pointers is:

```text
right - left = n - 1
```

During every unsuccessful iteration, exactly one pointer moves towards the other.

Therefore, the distance between them decreases by one.

The algorithm performs at most `n - 1` sum comparisons before finding the guaranteed solution.

Each iteration requires a constant number of operations.

| Operation | Complexity |
|---|---|
| Pointer initialization | O(1) |
| Calculating the sum | O(1) |
| Comparing with the target | O(1) |
| Moving a pointer | O(1) |
| Maximum number of iterations | O(n) |
| Returning the indices | O(1) |

Combining these operations:

```text
T(n) = O(n × 1)

     = O(n)
```

**Final Time Complexity: O(n)**

### Why This Is Not O(n²)

Although two pointers are used, they do not independently traverse the entire array for every element.

Both pointers move within the same shrinking search region.

The algorithm never resets either pointer to its original position.

Therefore, the total number of pointer movements is linear rather than quadratic.

### Space Complexity

The implementation uses only three working variables:

```python
left
right
total
```

The returned list contains exactly two indices, regardless of the input size.

No additional arrays, dictionaries, sets or recursive calls are required.

```text
S(n) = O(1) + O(1)

     = O(1)
```

**Final Auxiliary Space Complexity: O(1)**

### Best, Average and Worst Cases

| Case | Time Complexity | Auxiliary Space |
|---|---|---|
| Best case | O(1) | O(1) |
| Average case | O(n) under a typical input distribution | O(1) |
| Worst case | O(n) | O(1) |

The best case occurs when the first and last elements already produce the required sum.

The worst case occurs when multiple pointer movements are required before finding the correct pair.

---

## Edge Cases

| Input Array | Target | Expected Output | Scenario |
|---|---:|---|---|
| `[2,7,11,15]` | 9 | `[1,2]` | Standard example |
| `[2,3,4]` | 6 | `[1,3]` | Endpoints form the answer |
| `[-1,0]` | -1 | `[1,2]` | Negative target |
| `[1,1]` | 2 | `[1,2]` | Minimum length with duplicates |
| `[0,0]` | 0 | `[1,2]` | Both elements zero |
| `[-5,2,8]` | 3 | `[1,3]` | Individual element greater than target |
| `[-5,-3,-1]` | -8 | `[1,2]` | All negative elements |
| `[-3,-1,0,2,5]` | 0 | `[3,3]` is invalid; this input has no valid pair | Same element cannot be reused |
| `[1,2,4,7,11]` | 9 | `[2,4]` | Both pointers move |
| `[1,1,3,5]` | 2 | `[1,2]` | Duplicate values |
| `[-1000,1000]` | 0 | `[1,2]` | Boundary values |
| `[1,2,3,4,5]` | 9 | `[4,5]` | Answer near the right boundary |

Inputs without a valid pair are outside the problem constraints. The invalid-input example illustrates why the loop must prevent using the same element twice.

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Runtime | 6 ms |
| Runtime Beats | 72.92% |
| Memory Usage | 22.46 MB |
| Memory Beats | 48.30% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| Original Array Modified | No |
| Additional Data Structures | None |
| Submission Date | December 21, 2026 |
| Submission Time | 11:48 AM |

## Performance Analysis

The submitted solution achieved a runtime of 6 ms and memory usage of 22.46 MB.

The algorithm avoids nested loops by using the sorted nature of the input array.

Instead of examining every possible pair, it eliminates an impossible candidate during each unsuccessful iteration.

The solution also satisfies the constant auxiliary space requirement.

LeetCode's reported memory usage includes input storage, the Python runtime and other execution overhead.

Runtime and memory percentiles may vary between submissions. Theoretical complexity and correctness remain the primary measures of algorithmic efficiency.

---

## Comparison of Possible Approaches

### Approach 1 — Brute Force

Examine every possible pair using nested loops.

```python
for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            return [i + 1, j + 1]
```

Complexity:

```text
Time: O(n²)
Auxiliary space: O(1)
```

Although this approach satisfies the space requirement, it does not take advantage of the sorted input.

### Approach 2 — Hash Map

Store previously encountered elements and search for their required complements.

Complexity:

```text
Time: O(n) average
Auxiliary space: O(n)
```

This provides efficient average-time lookup but violates the constant auxiliary space requirement.

### Approach 3 — Binary Search

For each element, calculate the required complement and search for it in the remaining sorted portion of the array.

Complexity:

```text
Time: O(n log n)
Auxiliary space: O(1)
```

This approach uses sorted input but requires repeated searches.

### Approach 4 — Opposite-Direction Two Pointers

Maintain pointers at opposite ends and adjust them according to the current sum.

Complexity:

```text
Time: O(n)
Auxiliary space: O(1)
```

This satisfies both the time efficiency objective and the constant auxiliary space requirement.

## Approach Comparison Table

| Approach | Time Complexity | Auxiliary Space | Meets Space Requirement |
|---|---|---|---|
| Brute force | O(n²) | O(1) | Yes |
| Hash map | O(n) average | O(n) | No |
| Binary search | O(n log n) | O(1) | Yes |
| Two pointers | O(n) | O(1) | Yes |

The opposite-direction two-pointer approach achieves optimal worst-case time complexity while requiring constant auxiliary space.

Only the two-pointer implementation was submitted.

---

## Comparison With Previously Solved Problems

| Problem | Main Technique |
|---|---|
| #344 — Reverse String | Opposite-direction pointer movement |
| #283 — Move Zeroes | Forward partition pointer |
| #75 — Sort Colors | Three-way partitioning |
| #905 — Sort Array By Parity | Two-way partitioning |
| #80 — Remove Duplicates from Sorted Array II | Reading and writing pointers |
| #2460 — Apply Operations to an Array | Simulation and in-place rearrangement |
| #977 — Squares of a Sorted Array | Opposite-direction endpoint selection |
| #167 — Two Sum II | Opposite-direction candidate elimination |

## Connection With Squares of a Sorted Array

Both problems use pointers initialized at opposite ends of a sorted array.

```python
left = 0
right = len(nums) - 1
```

However, the purpose of pointer movement differs.

In Squares of a Sorted Array, the endpoint producing the largest square is selected and moved into the result array.

In Two Sum II, the relationship between the current sum and the target determines which candidate can be eliminated.

| Feature | Squares of a Sorted Array | Two Sum II |
|---|---|---|
| Input | Sorted array | Sorted array |
| Comparison | Squared endpoint values | Sum against target |
| Pointer movement | Remove selected endpoint | Eliminate impossible candidate |
| Result | Sorted squared array | Two indices |
| Time complexity | O(n) | O(n) |
| Auxiliary space excluding output | O(1) | O(1) |

This problem demonstrates that the same pointer initialization can support different algorithms depending on the properties of the input and the required result.

## Connection With Previous Partitioning Problems

In problems such as Move Zeroes and Sort Array By Parity, both pointers move towards the right while maintaining classified regions.

In Two Sum II, the pointers move towards each other while maintaining a region containing possible solutions.

The main distinction is between rearranging elements and eliminating search candidates.

---

## Concepts Used

### Opposite-Direction Two Pointers

```python
left = 0
right = len(numbers) - 1
```

Maintaining two boundaries around the remaining search region.

### Target-Based Comparison

```python
total = numbers[left] + numbers[right]
```

Calculating the sum of the currently selected elements.

### Conditional Pointer Movement

```python
elif total < target:
    left += 1
else:
    right -= 1
```

Selecting which boundary to move according to the relationship between the current sum and the target.

### Sorted Array Properties

Using the ordering of elements to eliminate impossible candidates without examining every pair.

### Search Space Reduction

Reducing the number of remaining candidates during each unsuccessful iteration.

### Dynamic Loop Termination

```python
while left < right:
```

Continuing the search while two distinct candidate positions remain.

### Early Return

```python
if total == target:
    return [left + 1, right + 1]
```

Terminating immediately when the correct pair is found.

### Index Conversion

Converting Python's zero-based indices into the required 1-based output.

### Loop Invariants

Maintaining the property that the valid pair remains inside the current search region until it is found.

---

## Mistakes and Corrections

| Initial Mistake | Correction |
|---|---|
| Compared individual elements with the target | Compare the combined sum with the target |
| Used an additional backward traversal index | Use the left and right pointers directly |
| Used a fixed `for` loop | Use a dynamically controlled `while` loop |
| Did not explicitly handle sums greater than the target | Decrement the right pointer |
| Checked for the correct pair after the loop | Check equality during every iteration |
| Printed zero-based indices | Return 1-based indices |
| Did not explicitly prevent using the same element | Maintain `left < right` |

## Key Learnings

- Applying opposite-direction two pointers to sorted array search problems.
- Understanding how sorted input enables efficient candidate elimination.
- Comparing combined values instead of individual elements.
- Handling negative numbers correctly.
- Recognizing when to increase or decrease the current sum.
- Using a `while` loop for independent pointer movement.
- Eliminating unnecessary traversal variables.
- Preventing the same element from being selected twice.
- Understanding zero-based and 1-based indexing.
- Using early termination when the answer is found.
- Replacing quadratic pair searching with linear traversal.
- Achieving constant auxiliary space without a hash map.
- Understanding the reasoning behind pointer movement instead of memorizing conditions.
- Identifying the difference between developing an algorithmic approach and completing its implementation independently.

## Personal Takeaway

I independently recognized that this problem could be solved using two pointers because the input array was already sorted.

My initial implementation placed the pointers at opposite ends of the array and attempted to adjust their positions based on comparisons with the target.

However, I struggled with determining the correct conditions for pointer movement and controlling the traversal.

I intended to receive help correcting my existing implementation, but I received the complete solution before finishing my independent attempt.

Therefore, although the initial two-pointer idea was developed independently, the final accepted implementation was solution-assisted.

The most important lesson from this problem is that pointer movement must be supported by logical reasoning.

When the current sum is smaller than the target, the smallest remaining candidate can be eliminated. When the current sum is greater than the target, the largest remaining candidate can be eliminated.

Understanding why these operations are valid is more important than simply remembering the implementation.

I plan to revisit this problem independently, without referring to the existing solution, to strengthen my understanding of opposite-direction two pointers and conditional search space reduction.

## Conclusion

I completed Two Sum II using an opposite-direction two-pointer approach.

The algorithm takes advantage of sorted input to eliminate impossible candidates and identify the required pair without nested loops or additional data structures.

- **Time Complexity:** O(n)
- **Auxiliary Space Complexity:** O(1)
- **Runtime:** 6 ms
- **Memory Usage:** 22.46 MB
- **Submission Status:** Accepted

This problem strengthened my understanding of sorted array searching, conditional pointer movement, candidate elimination, loop control and index conversion.

Independent revision is planned to reinforce the implementation.