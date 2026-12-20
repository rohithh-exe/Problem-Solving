# LeetCode 977 — Squares of a Sorted Array

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 977 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Two Pointers, Sorting |
| Approach | Opposite-Direction Two Pointers |
| Status | Accepted |
| Date Solved | December 20, 2026 |
| Problem Link | [Squares of a Sorted Array](https://leetcode.com/problems/squares-of-a-sorted-array/) |

## Problem Statement

Given an integer array `nums` sorted in non-decreasing order, return an array containing the square of each element, also sorted in non-decreasing order.

Although the original array is sorted, squaring negative numbers can change their relative order.

The objective is to produce the sorted squared array efficiently.

### Follow-Up

Develop an algorithm with O(n) time complexity instead of squaring every element and sorting the resulting array.

## Examples

### Example 1

```python
Input: nums = [-4,-1,0,3,10]
Output: [0,1,9,16,100]
```

Explanation:

```text
Original array: [ -4, -1, 0, 3, 10]
Squared array:  [ 16,  1, 0, 9, 100]
Sorted result:  [  0,  1, 9, 16, 100]
```

### Example 2

```python
Input: nums = [-7,-3,2,3,11]
Output: [4,9,9,49,121]
```

### Example 3

```python
Input: nums = [-5,-3,-1]
Output: [1,9,25]
```

## Constraints

- `1 <= nums.length <= 10000`
- `-10000 <= nums[i] <= 10000`
- The input array is sorted in non-decreasing order.

---

## Initial Thought Process

The main challenge in this problem is that squaring a sorted array does not necessarily produce another sorted array.

For example:

```python
nums = [-4,-1,0,3,10]
```

Squaring each element produces:

```python
[16,1,0,9,100]
```

Although the original array is sorted, the squared values are not.

A straightforward approach would be to square every element and sort the resulting array.

However, this requires O(n log n) worst-case time complexity.

The follow-up requires an O(n) solution that takes advantage of the fact that the original array is already sorted.

I needed guidance to understand how opposite-direction pointers could be used to construct the sorted result without performing an additional sorting operation.

## Key Observation

The largest squared value in a sorted integer array must come from either the first element or the last element.

Consider:

```python
nums = [-4,-1,0,3,10]
```

The first and last elements are:

```text
First element = -4
Last element  = 10
```

Their squared values are:

```text
(-4)² = 16
 10²  = 100
```

The largest squared value is `100`.

Therefore, it belongs at the last position of the result array.

After placing it, the right pointer moves towards the left.

The same process is repeated with the remaining elements.

---

## Difficulties Faced

### 1. Understanding the Effect of Negative Numbers

A smaller negative number can produce a larger squared value.

For example:

```text
-5 < -2

(-5)² = 25
(-2)² = 4

25 > 4
```

Therefore, comparing the original signed values is insufficient.

Their squared values or absolute values must be compared instead.

### 2. Identifying the Largest Squared Value

Initially, I needed guidance to recognize that the largest square must occur at one of the two endpoints of the remaining sorted array.

This observation eliminates the need to search the entire array during every iteration.

### 3. Constructing the Result Backwards

Since the algorithm identifies the largest remaining squared value during each iteration, the result must be constructed from right to left.

I correctly identified that the largest value should be placed at the end of the result array.

### 4. Selecting the Correct Endpoint

After placing the first squared value, I initially struggled to determine which endpoint should be selected next.

For example:

```text
Left value:  -4
Right value:  3

Left square:  16
Right square:  9
```

The correct choice is the left squared value, `16`, because it is larger.

The selection must depend on the squared values rather than the pointer positions or original signed values.

### 5. Combining Pointer Movement and Result Construction

I understood that the right pointer should move towards the left after its element has been used.

However, I needed assistance to combine both pointer movement conditions, backward result construction and loop control into a complete implementation.

The final implementation was completed through guided learning.

---

## Final Approach — Opposite-Direction Two Pointers

The solution maintains two pointers at opposite ends of the original array.

A separate result array of the same length is initialized.

During each iteration:

- Compare the squared values at the left and right pointers.
- Select the larger squared value.
- Place it into the next available position from the end of the result array.
- Move the selected pointer towards the center.

This process continues until every element has been processed.

## Variables Used

| Variable | Initial Value | Purpose |
|---|---|---|
| `n` | `len(nums)` | Length of the input array |
| `result` | `[0] * n` | Stores the sorted squared values |
| `left` | 0 | Points to the first remaining element |
| `right` | `n - 1` | Points to the last remaining element |
| `i` | `n - 1` | Tracks the next available result position |

## Understanding the Implementation

### Step 1 — Initialize the Result Array

```python
n = len(nums)
result = [0] * n
```

For an input containing five elements:

```python
result = [0,0,0,0,0]
```

The array is preallocated so that squared values can be inserted directly at their correct indices.

### Step 2 — Initialize the Pointers

```python
left = 0
right = n - 1
```

The pointers initially refer to the first and last elements.

```text
Index:    0    1    2    3    4
Array:   [-4,  -1,   0,   3,  10]
           ^                   ^
          left                right
```

### Step 3 — Traverse the Result Array Backwards

```python
for i in range(n - 1, -1, -1):
```

For an array of length five:

```python
range(4, -1, -1)
```

The generated indices are:

```text
4, 3, 2, 1, 0
```

The stopping value `-1` is excluded.

This allows the algorithm to fill the result array from the largest position to the smallest position.

### Step 4 — Compare the Squared Values

```python
if nums[left] ** 2 > nums[right] ** 2:
```

The comparison determines which endpoint produces the larger square.

### Case 1 — Left Square Is Larger

```python
result[i] = nums[left] ** 2
left += 1
```

The left squared value is placed into the result array.

The left pointer moves one position towards the right because its previous element has already been processed.

### Case 2 — Right Square Is Larger or Equal

```python
else:
    result[i] = nums[right] ** 2
    right -= 1
```

The right squared value is placed into the result array.

The right pointer moves one position towards the left.

When both squared values are equal, either endpoint can be selected without affecting correctness.

My submitted implementation selects the right endpoint in this situation.

## Pointer Movement Summary

| Condition | Selected Value | Pointer Update |
|---|---|---|
| Left square > Right square | Left square | `left += 1` |
| Left square < Right square | Right square | `right -= 1` |
| Left square == Right square | Right square | `right -= 1` |

The result index moves backwards during every iteration, regardless of which endpoint is selected.

## Algorithm

1. Calculate the length of the input array.
2. Initialize a result array containing `n` zeros.
3. Initialize `left = 0`.
4. Initialize `right = n - 1`.
5. Traverse the result array backwards from index `n - 1` to index `0`.
6. Compare the squared values at the left and right pointers.
7. If the left square is larger:
   - Store it at `result[i]`.
   - Increment the left pointer.
8. Otherwise:
   - Store the right square at `result[i]`.
   - Decrement the right pointer.
9. Repeat until every result position has been filled.
10. Return the result array.

## Python Solution

```python
class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n = len(nums)
        result = [0] * n
        left = 0
        right = n - 1

        for i in range(n - 1, -1, -1):
            if nums[left] ** 2 > nums[right] ** 2:
                result[i] = nums[left] ** 2
                left += 1
            else:
                result[i] = nums[right] ** 2
                right -= 1

        return result
```

---

## Complete Step-by-Step Dry Run

### Input

```python
nums = [-4,-1,0,3,10]
```

### Initialization

```python
n = 5
result = [0,0,0,0,0]
left = 0
right = 4
```

The backward loop is:

```python
for i in range(4, -1, -1):
```

### Iteration 1

**Current state:**

```python
i = 4
left = 0
right = 4
result = [0,0,0,0,0]
```

Current endpoint values:

```text
nums[left]  = nums[0] = -4
nums[right] = nums[4] = 10
```

Evaluate the condition:

```text
nums[left] ** 2 > nums[right] ** 2

(-4)² > 10²

16 > 100

False
```

The `if` block is skipped.

The `else` block executes:

```python
result[i] = nums[right] ** 2
```

Substitute the values:

```text
result[4] = 10²
result[4] = 100
```

Update the right pointer:

```text
right -= 1
right = 4 - 1
right = 3
```

The left pointer remains unchanged.

**State after iteration 1:**

```python
result = [0,0,0,0,100]
left = 0
right = 3
```

The largest squared value has been placed correctly.

---

### Iteration 2

**Current state:**

```python
i = 3
left = 0
right = 3
result = [0,0,0,0,100]
```

Current endpoint values:

```text
nums[left]  = nums[0] = -4
nums[right] = nums[3] = 3
```

Evaluate the condition:

```text
(-4)² > 3²

16 > 9

True
```

The `if` block executes.

```python
result[i] = nums[left] ** 2
```

Substitute the values:

```text
result[3] = (-4)²
result[3] = 16
```

Update the left pointer:

```text
left += 1
left = 0 + 1
left = 1
```

The `else` block is skipped.

The right pointer remains unchanged.

**State after iteration 2:**

```python
result = [0,0,0,16,100]
left = 1
right = 3
```

The second-largest squared value has been placed correctly.

---

### Iteration 3

**Current state:**

```python
i = 2
left = 1
right = 3
result = [0,0,0,16,100]
```

Current endpoint values:

```text
nums[left]  = nums[1] = -1
nums[right] = nums[3] = 3
```

Evaluate the condition:

```text
(-1)² > 3²

1 > 9

False
```

The `else` block executes.

```python
result[i] = nums[right] ** 2
```

Substitute the values:

```text
result[2] = 3²
result[2] = 9
```

Update the right pointer:

```text
right -= 1
right = 3 - 1
right = 2
```

The left pointer remains unchanged.

**State after iteration 3:**

```python
result = [0,0,9,16,100]
left = 1
right = 2
```

---

### Iteration 4

**Current state:**

```python
i = 1
left = 1
right = 2
result = [0,0,9,16,100]
```

Current endpoint values:

```text
nums[left]  = nums[1] = -1
nums[right] = nums[2] = 0
```

Evaluate the condition:

```text
(-1)² > 0²

1 > 0

True
```

The `if` block executes.

```python
result[i] = nums[left] ** 2
```

Substitute the values:

```text
result[1] = (-1)²
result[1] = 1
```

Update the left pointer:

```text
left += 1
left = 1 + 1
left = 2
```

The right pointer remains unchanged.

**State after iteration 4:**

```python
result = [0,1,9,16,100]
left = 2
right = 2
```

Both pointers now refer to the same remaining element.

---

### Iteration 5

**Current state:**

```python
i = 0
left = 2
right = 2
result = [0,1,9,16,100]
```

Current endpoint values:

```text
nums[left]  = nums[2] = 0
nums[right] = nums[2] = 0
```

Evaluate the condition:

```text
0² > 0²

0 > 0

False
```

Since the comparison uses the strict greater-than operator, the `else` block executes.

```python
result[i] = nums[right] ** 2
```

Substitute the values:

```text
result[0] = 0²
result[0] = 0
```

Update the right pointer:

```text
right -= 1
right = 2 - 1
right = 1
```

**State after iteration 5:**

```python
result = [0,1,9,16,100]
left = 2
right = 1
```

Every input element has now been processed.

The pointers have crossed, but no further array access occurs because the loop is complete.

### Loop Termination

The backward loop has processed all five result positions.

The function executes:

```python
return result
```

### Final Output

```python
[0,1,9,16,100]
```

## Complete Execution Table

| Iteration | `i` | `left` Before | `right` Before | Left Square | Right Square | Condition | Selected | `left` After | `right` After |
|---:|---:|---:|---:|---:|---:|---|---:|---:|---:|
| 1 | 4 | 0 | 4 | 16 | 100 | False | 100 | 0 | 3 |
| 2 | 3 | 0 | 3 | 16 | 9 | True | 16 | 1 | 3 |
| 3 | 2 | 1 | 3 | 1 | 9 | False | 9 | 1 | 2 |
| 4 | 1 | 1 | 2 | 1 | 0 | True | 1 | 2 | 2 |
| 5 | 0 | 2 | 2 | 0 | 0 | False | 0 | 2 | 1 |

## Result Array Transformation

The underscore represents an unfilled position for visualization. In the actual implementation, these positions initially contain zeros.

| Stage | Result Array |
|---|---|
| Initial | `[_,_,_,_,_]` |
| Iteration 1 | `[_,_,_,_,100]` |
| Iteration 2 | `[_,_,_,16,100]` |
| Iteration 3 | `[_,_,9,16,100]` |
| Iteration 4 | `[_,1,9,16,100]` |
| Iteration 5 | `[0,1,9,16,100]` |

---

## Visual Representation

```text
Original Array

[-4, -1, 0, 3, 10]
  ^             ^
 left          right

Compare 16 and 100
Select 100

Result: [_, _, _, _, 100]

--------------------------------

[-4, -1, 0, 3, 10]
  ^         ^
 left      right

Compare 16 and 9
Select 16

Result: [_, _, _, 16, 100]

--------------------------------

[-4, -1, 0, 3, 10]
      ^     ^
     left  right

Compare 1 and 9
Select 9

Result: [_, _, 9, 16, 100]

--------------------------------

[-4, -1, 0, 3, 10]
      ^  ^
   left right

Compare 1 and 0
Select 1

Result: [_, 1, 9, 16, 100]

--------------------------------

[-4, -1, 0, 3, 10]
         ^
      left,right

Compare 0 and 0
Select 0

Result: [0, 1, 9, 16, 100]
```

## Understanding the Remaining Search Region

During execution, the original array can be divided into three regions.

```text
+-------------+------------------+-------------+
|  Processed  |   Unprocessed    |  Processed  |
+-------------+------------------+-------------+
              ^                  ^
             left              right
```

The unprocessed region extends from index `left` through index `right`, inclusive.

Every iteration removes exactly one element from this region by moving one of the pointers.

The original array itself is never modified.

Only the boundaries of the remaining region change.

## Understanding the Result Array

The result array is constructed backwards.

```text
+----------------------+----------------------+
| Unfilled Positions   | Correctly Sorted     |
+----------------------+----------------------+
                       ^
                Next position
```

Every newly selected squared value is less than or equal to the previously selected value.

Therefore, placing these values from right to left produces a non-decreasing result.

## Why the Largest Square Must Be at an Endpoint

Because the original array is sorted, every element in the remaining region lies between its left and right endpoint values.

The element with the greatest absolute value must occur at one of those endpoints.

For any remaining element `x`:

```text
abs(x) <= max(abs(nums[left]), abs(nums[right]))
```

Squaring preserves the order of non-negative absolute values.

Therefore:

```text
x² <= max(nums[left]², nums[right]²)
```

This means the largest remaining square can be determined using only two comparisons of endpoint values, rather than searching the entire remaining array.

## Why the Result Is Filled Backwards

The algorithm selects squared values in descending order.

For the sample input, the selection order is:

```python
[100,16,9,1,0]
```

However, the required result must be in ascending order.

By inserting these values from the last index towards the first index, the final result becomes:

```python
[0,1,9,16,100]
```

This avoids performing another sorting operation or reversing the result afterwards.

---

## Correctness of the Algorithm

### Initialization

Initially, the left and right pointers cover the entire input array.

The result array contains no finalized elements.

Therefore, every input element remains available for processing.

### Selecting the Maximum Remaining Square

The largest squared value in the unprocessed region must occur at one of its endpoints.

Comparing the squared values at both pointers correctly identifies this maximum.

### Maintaining the Sorted Result

The selected maximum square is inserted into the rightmost unfilled position.

Since every subsequent selection comes from a smaller remaining region, its squared value cannot exceed the previously selected maximum.

Therefore, the filled portion of the result array remains correctly sorted.

### Maintaining the Unprocessed Region

After selecting an endpoint, its corresponding pointer moves towards the center.

This ensures that the selected input element is not processed again.

Each iteration removes exactly one element from the unprocessed region.

### Termination

The loop executes exactly `n` times.

During these iterations:

- Every input element is processed exactly once as a selected endpoint.
- Every squared value is inserted into the result array.
- Every result position is filled.
- The final result is sorted in non-decreasing order.

Therefore, the algorithm produces the required sorted squared array.

---

## Additional Dry Run — All Negative Numbers

### Input

```python
nums = [-5,-3,-1]
```

Initialization:

```python
result = [0,0,0]
left = 0
right = 2
```

| `i` | Left Square | Right Square | Condition | Selected | Result | `left` After | `right` After |
|---:|---:|---:|---|---:|---|---:|---:|
| 2 | 25 | 1 | True | 25 | `[0,0,25]` | 1 | 2 |
| 1 | 9 | 1 | True | 9 | `[0,9,25]` | 2 | 2 |
| 0 | 1 | 1 | False | 1 | `[1,9,25]` | 2 | 1 |

Final output:

```python
[1,9,25]
```

This example demonstrates that the algorithm correctly handles arrays containing only negative numbers.

## Additional Dry Run — All Positive Numbers

### Input

```python
nums = [1,2,3]
```

| `i` | Left Square | Right Square | Condition | Selected | Result |
|---:|---:|---:|---|---:|---|
| 2 | 1 | 9 | False | 9 | `[0,0,9]` |
| 1 | 1 | 4 | False | 4 | `[0,4,9]` |
| 0 | 1 | 1 | False | 1 | `[1,4,9]` |

Final output:

```python
[1,4,9]
```

## Additional Dry Run — Equal Squared Values

### Input

```python
nums = [-2,0,2]
```

| `i` | Left Square | Right Square | Condition | Selected | Result |
|---:|---:|---:|---|---:|---|
| 2 | 4 | 4 | False | 4 | `[0,0,4]` |
| 1 | 4 | 0 | True | 4 | `[0,4,4]` |
| 0 | 0 | 0 | False | 0 | `[0,4,4]` |

Final output:

```python
[0,4,4]
```

Equal squared values are handled correctly by the `else` condition.

Neither occurrence is lost.

---

## Complexity Analysis

Let `n` represent the number of elements in the input array.

### Time Complexity

The result array is initialized using:

```python
result = [0] * n
```

This requires O(n) time.

The backward loop:

```python
for i in range(n - 1, -1, -1):
```

Executes exactly `n` times.

During each iteration, the algorithm performs a constant number of operations:

- Squaring endpoint values.
- Comparing squared values.
- Assigning the selected square.
- Updating one pointer.

| Operation | Complexity |
|---|---|
| Calculating array length | O(1) |
| Initializing result array | O(n) |
| Pointer initialization | O(1) |
| Backward traversal | O(n) |
| Squared value comparison | O(1) per iteration |
| Result assignment | O(1) |
| Pointer movement | O(1) |
| Returning the result | O(1) |

Combining all operations:

```text
T(n) = O(n) + O(n)
     = O(2n)
     = O(n)
```

**Final Time Complexity: O(n)**

### Space Complexity

The implementation creates a result array containing `n` elements.

```python
result = [0] * n
```

This requires O(n) space.

The remaining variables require constant space:

```python
n
left
right
i
```

Therefore:

```text
Total additional space = O(n) + O(1)
                       = O(n)
```

**Space Complexity Including Output: O(n)**

**Auxiliary Space Excluding Output: O(1)**

The distinction is important because the result array is required by this implementation, while the algorithm uses only a constant number of additional working variables.

### Best, Average and Worst Cases

| Case | Time Complexity | Space Including Output | Auxiliary Space Excluding Output |
|---|---|---|---|
| Best case | O(n) | O(n) | O(1) |
| Average case | O(n) | O(n) | O(1) |
| Worst case | O(n) | O(n) | O(1) |

Regardless of whether the input contains positive numbers, negative numbers or zeros, the loop executes exactly `n` times.

## Optimality

The algorithm achieves optimal asymptotic time complexity because:

- Every input element must contribute one squared value to the output.
- The result contains exactly `n` elements.
- No additional sorting operation is required.
- The largest remaining square is identified in constant time.
- Every iteration finalizes one result position.

Producing an output containing `n` elements requires at least O(n) time.

Therefore, the submitted solution satisfies the linear-time follow-up requirement.

---

## Edge Cases

| Input | Expected Output | Scenario |
|---|---|---|
| `[-1]` | `[1]` | Single negative element |
| `[0]` | `[0]` | Single zero |
| `[5]` | `[25]` | Single positive element |
| `[-5,-3,-1]` | `[1,9,25]` | All negative numbers |
| `[1,2,3]` | `[1,4,9]` | All positive numbers |
| `[0,0,0]` | `[0,0,0]` | All zeros |
| `[-2,0,2]` | `[0,4,4]` | Equal endpoint squares |
| `[-4,-1,0,3,10]` | `[0,1,9,16,100]` | Mixed values |
| `[-7,-3,2,3,11]` | `[4,9,9,49,121]` | Repeated squares |
| `[-10,-5,1,2]` | `[1,4,25,100]` | Negative values with larger magnitude |
| `[-3,-3,3,3]` | `[9,9,9,9]` | Identical squared values |
| `[-10000,10000]` | `[100000000,100000000]` | Maximum absolute input values |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 137/137 |
| Runtime | 13 ms |
| Runtime Beats | 30.58% |
| Memory Usage | 20.78 MB |
| Memory Beats | 85.91% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Space Including Output | O(n) |
| Auxiliary Space Excluding Output | O(1) |
| Original Array Modified | No |
| Additional Sorting Required | No |
| Submission Date | December 20, 2026 |
| Submission Time | 6:57 PM |

## Performance Analysis

The submitted solution achieved a runtime of 13 ms and memory usage of 20.78 MB.

Although the runtime percentile is lower than some other submissions, the algorithm achieves the optimal linear-time complexity required by the follow-up.

The implementation calculates endpoint squares during comparison and recalculates the selected square during assignment.

These repeated arithmetic operations contribute a constant amount of additional work per iteration.

They do not change the overall time complexity.

LeetCode runtime and memory measurements may vary depending on implementation details and execution conditions.

Correctness and theoretical complexity remain the primary measures of algorithmic efficiency.

---

## Comparison of Possible Approaches

### Approach 1 — Squaring and Sorting

A straightforward alternative is to square every element and sort the resulting list.

```python
result = []

for i in nums:
    result.append(i ** 2)

result.sort()
```

Complexity:

```text
Time: O(n log n) worst case
Space including output: O(n)
```

This approach is simpler but does not satisfy the linear-time follow-up.

### Approach 2 — Opposite-Direction Two Pointers

The submitted implementation uses the sorted nature of the input to identify the largest remaining squared value directly.

Complexity:

```text
Time: O(n)
Space including output: O(n)
Auxiliary space excluding output: O(1)
```

No sorting operation is required.

### Approach Comparison Table

| Approach | Worst-Case Time | Space Including Output | Additional Sorting |
|---|---|---|---|
| Square and bubble sort | O(n²) | O(n) | Required |
| Square and built-in sort | O(n log n) | O(n) | Required |
| Merge negative and positive squared sequences | O(n) | O(n) | Not required |
| Opposite-direction two pointers | O(n) | O(n) | Not required |

Only the opposite-direction two-pointer implementation was submitted.

## Possible Further Optimization

The submitted implementation calculates squared endpoint values more than once during each iteration.

For example:

```python
if nums[left] ** 2 > nums[right] ** 2:
    result[i] = nums[left] ** 2
```

A possible improvement is to store both squared values in temporary variables before comparing them.

Another possibility is to compare absolute values and square only the selected endpoint.

Both changes could reduce repeated arithmetic operations.

However, they would not change the asymptotic time or space complexity.

These alternatives have not been submitted or benchmarked.

---

## Comparison With Previously Solved Problems

| Problem | Main Concept |
|---|---|
| #344 — Reverse String | Opposite-direction two pointers |
| #88 — Merge Sorted Array | Sorted array merging |
| #283 — Move Zeroes | Forward partition pointer |
| #922 — Sort Array By Parity II | Conditional pointer movement |
| #75 — Sort Colors | Three-way partitioning |
| #905 — Sort Array By Parity | Two-way partitioning |
| #80 — Remove Duplicates from Sorted Array II | Reading and writing pointers |
| #2460 — Apply Operations to an Array | Simulation and in-place rearrangement |
| #977 — Squares of a Sorted Array | Opposite-direction selection |

## Difference Between Forward and Opposite-Direction Two Pointers

In previous array partitioning problems, I used a traversal pointer and a separate pointer that moved in the same direction.

For example, in Sort Array By Parity:

```python
z = 0

for i in range(len(nums)):
    if nums[i] % 2 == 0:
        nums[i], nums[z] = nums[z], nums[i]
        z += 1
```

Both pointers move towards the right.

In Squares of a Sorted Array:

```python
left = 0
right = n - 1
```

The pointers start at opposite ends and move towards each other.

| Feature | Forward Two Pointers | Opposite-Direction Two Pointers |
|---|---|---|
| Starting positions | Beginning | Opposite ends |
| Movement | Same direction | Towards each other |
| Main purpose | Filtering and partitioning | Comparing endpoints |
| Example | Sort Array By Parity | Squares of a Sorted Array |

This problem introduced another application of the two-pointer technique beyond in-place partitioning.

---

## Concepts Used

### Opposite-Direction Two Pointers

```python
left = 0
right = n - 1
```

Maintaining a shrinking unprocessed region from both ends of the array.

### Squared Value Comparison

```python
nums[left] ** 2 > nums[right] ** 2
```

Comparing numerical magnitudes after squaring rather than comparing the original signed values.

### Backward Traversal

```python
for i in range(n - 1, -1, -1):
```

Constructing the result from the largest position towards the smallest position.

### Preallocated Result Array

```python
result = [0] * n
```

Creating a fixed-size output list that supports direct index-based assignment.

### Conditional Pointer Movement

```python
left += 1
```

```python
right -= 1
```

Moving only the pointer corresponding to the selected endpoint.

### Greedy Selection

Selecting the largest remaining squared value during every iteration and placing it directly into its final position.

### Loop Invariants

Maintaining a correctly sorted result suffix and a shrinking unprocessed input region.

### Constraint-Based Optimization

Using the sorted nature of the input to eliminate unnecessary sorting.

## Key Learnings

- Understanding how squaring affects the order of negative numbers.
- Identifying the largest squared value using array endpoints.
- Applying opposite-direction two pointers.
- Constructing a result array backwards.
- Understanding Python's reverse `range()` traversal.
- Moving pointers conditionally based on comparisons.
- Handling equal squared values correctly.
- Maintaining a shrinking unprocessed region.
- Recognizing opportunities to avoid sorting.
- Understanding the difference between output space and auxiliary working space.
- Improving an O(n log n) sorting-based approach to O(n).
- Recognizing the difference between guided learning and independent mastery.

## Personal Takeaway

This problem introduced me to a different application of the two-pointer technique.

Although I had previously practiced in-place partitioning and array rearrangement, I needed guidance to understand how opposite-direction pointers could be used to produce a sorted squared array.

During the guided explanation, I correctly identified that the largest squared value should be placed at the end of the result array and that the right pointer should move towards the left after its element was selected.

However, I struggled to independently combine the squared value comparisons, pointer movements and backward traversal into a complete implementation.

I referred to the complete solution before submitting it.

Although the submission was accepted and achieved optimal time complexity, I have not independently mastered this problem yet.

I plan to revisit this problem without referring to the existing implementation and reinforce the opposite-direction two-pointer pattern through similar array problems.

The main lesson is that recognizing the properties of sorted input can eliminate unnecessary operations and lead to more efficient algorithms.

## Conclusion

I completed Squares of a Sorted Array using an opposite-direction two-pointer approach.

The algorithm compares squared values at both endpoints and constructs the result backwards, eliminating the need for an additional sorting operation.

- **Time Complexity:** O(n)
- **Space Including Output:** O(n)
- **Auxiliary Space Excluding Output:** O(1)
- **Test Cases Passed:** 137/137
- **Submission Status:** Accepted

This problem strengthened my understanding of two pointers, backward traversal, sorted array properties, greedy selection and complexity optimization.

Independent revision is planned to reinforce the implementation.