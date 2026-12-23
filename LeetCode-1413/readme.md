# LeetCode 1413 — Minimum Value to Get Positive Step by Step Sum

## Problem Information

| Information | Details |
|---|---|
| Problem Number | 1413 |
| Difficulty | Easy |
| Language | Python |
| Topic | Array |
| Pattern | Running Sum / Prefix Sum |
| Status | Accepted |
| Date Solved | December 23, 2026 |

**Problem Link:** [Minimum Value to Get Positive Step by Step Sum](https://leetcode.com/problems/minimum-value-to-get-positive-step-by-step-sum/)

---

## Problem Statement

Given an array of integers `nums`, find the minimum positive starting value such that the step-by-step sum of the starting value and the array elements is never less than `1`.

## Examples

### Example 1

```text
Input: nums = [-3,2,-3,4,2]
Output: 5
```

Starting with `5`, the step-by-step sums are:

```text
5 → 2 → 4 → 1 → 5 → 7
```

All the values are greater than or equal to `1`.

### Example 2

```text
Input: nums = [1,2]
Output: 1
```

Since all the elements are positive, the minimum starting value is `1`.

### Example 3

```text
Input: nums = [1,-2,-3]
Output: 5
```

## Constraints

- `1 <= nums.length <= 100`
- `-100 <= nums[i] <= 100`

---

## My Initial Approach

Initially, I tried using a while loop to calculate the running sum and increase the starting value whenever the sum became less than `1`.

However, I struggled to implement this approach correctly.

### Original Implementation

```python
nums = [-3,2,-3,4,2]
st = 0
res = 0
i = 0
while i <= len(nums):
    res = st + nums[i]
    res = res + nums[i]
    print(res)
    # if res < 1:
    #     st += 1
print(st)

# for i in range(len(nums)):
#     res = count + nums[i]
```

### Problems With My Initial Implementation

- I did not increment `i`, which resulted in an infinite loop.
- I added the current element twice.
- The condition `i <= len(nums)` could cause an index error if the index was incremented.
- I could not properly implement the logic for increasing the starting value.
- I did not maintain the running sum correctly.

I was unable to complete this approach and referred to the running sum solution.

---

## Final Approach — Running Sum With Minimum Tracking

After understanding the solution, I learned that there is no need to repeatedly test different starting values.

Instead, the minimum running sum can be used to calculate the required starting value.

I initialized two variables:

- `total` to maintain the running sum.
- `minimum` to track the lowest running sum.

During each iteration, I added the current element to `total` and updated `minimum`.

Finally, I returned:

```python
1 - minimum
```

This gives the minimum starting value required to keep every step-by-step sum greater than or equal to `1`.

### Final Python Solution

```python
class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        minimum = 0
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            minimum = min(minimum,total)
        return 1 - minimum
```

### Variables Used

| Variable | Purpose |
|---|---|
| `nums` | Input array |
| `total` | Stores the current running sum |
| `minimum` | Stores the lowest running sum, including the initial zero |
| `i` | Current array index |

---

## Algorithm

1. Initialize `minimum` and `total` as `0`.
2. Traverse the array using a for loop.
3. Add the current element to `total`.
4. Compare `minimum` and `total` using the `min()` function.
5. Update `minimum` whenever a lower running sum is found.
6. Return `1 - minimum`.

---

## Dry Run

### Input

```python
nums = [-3,2,-3,4,2]
```

### Initial Values

```text
minimum = 0
total = 0
```

### Iteration Table

| Index | Element | Running Sum | Minimum Sum |
|---:|---:|---:|---:|
| 0 | -3 | -3 | -3 |
| 1 | 2 | -1 | -3 |
| 2 | -3 | -4 | -4 |
| 3 | 4 | 0 | -4 |
| 4 | 2 | 2 | -4 |

### Running Sum Representation

```text
Elements:      -3    2   -3    4    2
                ↓    ↓    ↓    ↓    ↓
Running Sum:   -3   -1   -4    0    2
                          ↑
                      Minimum
```

The lowest running sum is `-4`.

### Calculating the Starting Value

```text
Starting Value = 1 - minimum
               = 1 - (-4)
               = 5
```

### Verification

| Operation | Result |
|---|---:|
| 5 + (-3) | 2 |
| 2 + 2 | 4 |
| 4 + (-3) | 1 |
| 1 + 4 | 5 |
| 5 + 2 | 7 |

All the results are greater than or equal to `1`.

If the starting value were `4`, the running sum would become `0` at the third element.

Therefore, `5` is the minimum valid starting value.

### Final Output

```text
5
```

---

## Why Initialize Minimum as Zero?

The starting value must always be a positive integer.

Consider an array containing only positive numbers:

```python
nums = [1,2,3]
```

The running sums are:

```text
1, 3, 6
```

If the minimum were initialized with the first element, the minimum would remain `1`, resulting in:

```text
1 - 1 = 0
```

However, `0` is not a valid positive starting value.

By initializing `minimum = 0`, the returned starting value will always be at least `1`.

---

## Why This Solution Works

Every step-by-step sum is the starting value added to the corresponding running sum.

```text
Starting Value + Running Sum >= 1
```

The lowest running sum requires the largest compensation.

Therefore:

```text
Starting Value + Minimum Sum >= 1

Starting Value >= 1 - Minimum Sum
```

By returning `1 - minimum`, the lowest step-by-step sum becomes exactly `1` when the minimum running sum is negative.

All other step-by-step sums will also be greater than or equal to `1`.

Any smaller positive starting value would fail at the lowest running sum.

---

## Complexity Analysis

### Time Complexity — O(n)

The array is traversed only once.

During each iteration, addition and minimum comparison take constant time.

```text
n iterations × O(1) = O(n)
```

**Overall Time Complexity: O(n)**

### Space Complexity — O(1)

Only a constant number of variables are used.

No additional arrays or data structures are required.

**Overall Auxiliary Space Complexity: O(1)**

---

## Approach Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Testing Different Starting Values | O(n × S) | O(1) |
| Prefix Sum Array | O(n) | O(n) |
| Running Sum With Minimum Tracking | O(n) | O(1) |

Here, `S` represents the number of starting values tested in the brute-force approach.

The final approach avoids testing multiple starting values and does not require storing every prefix sum.

The first two approaches are included for theoretical comparison.

---

## Edge Cases

| Input | Expected Output | Reason |
|---|---:|---|
| `[1,2,3]` | 1 | All positive elements |
| `[-1,-2,-3]` | 7 | All negative elements |
| `[0,0,0]` | 1 | All zero elements |
| `[-5]` | 6 | Single negative element |
| `[5]` | 1 | Single positive element |
| `[1,-1]` | 1 | Running sum never becomes negative |
| `[1,-2,-3]` | 5 | Minimum running sum is -4 |
| `[-3,2,-3,4,2]` | 5 | Mixed positive and negative elements |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 59/59 |
| Runtime | 0 ms |
| Runtime Percentile | 100.00% |
| Memory Usage | 19.15 MB |
| Memory Percentile | 51.05% |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| Submitted On | December 23, 2026 |

---

## Mistakes I Made

| Mistake | Correction |
|---|---|
| Did not increment the while loop index | Used a for loop for traversal |
| Incorrect loop boundary | Used `range(len(nums))` |
| Added the current element twice | Added each element only once |
| Tried repeatedly increasing the starting value | Calculated the required value using the minimum running sum |
| Failed to maintain the running sum | Used a separate variable to accumulate the elements |

## Concepts Practised

- Array traversal
- Running sum
- Prefix sum
- Minimum value tracking
- Loop boundaries
- Mathematical problem-solving
- Constant space optimization
- Edge case handling

## Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| 1480. Running Sum of 1D Array | Easy | Running Sum |
| 1732. Find the Highest Altitude | Easy | Running Sum and Maximum Tracking |
| 2574. Left and Right Sum Differences | Easy | Running Sum |
| 724. Find Pivot Index | Easy | Prefix and Suffix Sum |

---

## My Problem-Solving Experience

I initially tried solving this problem independently using a while loop, but I struggled with both the logic and implementation.

I gave up on my initial approach and referred to the solution. After understanding the concept of tracking the minimum running sum, I rewrote the solution using a for loop and successfully submitted it.

Although the solution was accepted with optimal complexity, I did not develop the final approach independently.

**Solving Method:** Solution-assisted.

**Independent Reattempt:** Pending.

## Key Learnings

- Running sums can be used to identify the lowest accumulated value.
- Not every problem requires repeatedly testing different possible answers.
- Tracking a minimum value during traversal can reduce unnecessary calculations.
- A mathematical relationship can help simplify an implementation.
- Initializing variables correctly is important for handling edge cases.

## Personal Takeaway

Even though I had already practised running sum problems, I struggled to identify how the concept could be applied to this problem.

I need to improve my ability to understand the relationship between the given conditions and the required result before starting the implementation.

Instead of giving up when my first approach fails, I should dry-run my logic, identify the mistakes and try developing another approach independently.

## Conclusion

I successfully completed this problem using running sum and minimum tracking with O(n) time complexity and O(1) auxiliary space complexity.

I need to reattempt this problem independently to ensure that I have properly understood the approach rather than just remembering the solution.