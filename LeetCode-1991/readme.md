# LeetCode 1991 — Find the Middle Index in Array

## Problem Information

| Information | Details |
|---|---|
| Problem Number | 1991 |
| Problem Name | Find the Middle Index in Array |
| Difficulty | Easy |
| Language | Python |
| Topic | Array |
| Pattern | Running Sum / Prefix Sum |
| Status | Accepted |
| Date Solved | December 23, 2026 |

**Problem Link:** [Find the Middle Index in Array](https://leetcode.com/problems/find-the-middle-index-in-array/)

---

## Problem Statement

Given an integer array `nums`, find the leftmost middle index where the sum of all elements to its left is equal to the sum of all elements to its right.

The current element should not be included in either sum.

If no such index exists, return `-1`.

## Examples

### Example 1

```text
Input: nums = [2,3,-1,8,4]
Output: 3
```

Explanation:

```text
Left Sum  = 2 + 3 + (-1) = 4
Right Sum = 4
```

Both sums are equal at index `3`.

### Example 2

```text
Input: nums = [1,-1,4]
Output: 2
```

```text
Left Sum  = 1 + (-1) = 0
Right Sum = 0
```

Therefore, index `2` is the middle index.

### Example 3

```text
Input: nums = [2,5]
Output: -1
```

There is no index where both sums are equal.

## Constraints

- `1 <= nums.length <= 100`
- `-1000 <= nums[i] <= 1000`

---

## My Initial Approach

After solving the Find Pivot Index problem, I noticed that this problem follows the same running sum pattern.

Instead of calculating the left and right sums separately for every index, I maintained both sums using two variables.

I calculated the total sum of the array and initialized the left sum as zero.

During each iteration, I subtracted the current element from the total sum before comparing both sums. After the comparison, I added the current element to the left sum.

### Original Implementation

```python
nums = [2,3,-1,8,4]
total = sum(nums)
left = 0

for i in range(len(nums)):
    total -= nums[i]
    if total == left:
        print(i)
    left += nums[i]

print(-1)
```

I used print statements in my local implementation to check the result.

The running sum logic was correct. For the LeetCode submission, I needed to use return statements instead of print statements to stop the function after finding the first valid index.

Unlike my previous pivot index problem, I was able to arrange the sum updates correctly without requiring hints.

---

## Final Approach — Running Sum

The final approach maintains the left and right sums without using any additional arrays.

For every index, the current element is removed from the total sum before checking equality.

If both sums are equal, the current index is returned immediately. Otherwise, the current element is added to the left sum, and the iteration continues.

### Final Python Solution

```python
class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0

        for i in range(len(nums)):
            total -= nums[i]
            if total == left:
                return i
            left += nums[i]

        return -1
```

### Variables Used

| Variable | Purpose |
|---|---|
| `nums` | Input array |
| `total` | Maintains the remaining right sum during comparison |
| `left` | Maintains the sum of elements before the current index |
| `i` | Current index |

---

## Algorithm

1. Calculate the total sum of the array.
2. Initialize `left = 0`.
3. Traverse the array using a for loop.
4. Subtract the current element from `total`.
5. Compare the left and right sums.
6. Return the current index if both sums are equal.
7. Otherwise, add the current element to `left`.
8. Return `-1` if no middle index is found.

---

## Dry Run

### Input

```python
nums = [2,3,-1,8,4]
```

### Initial Values

```text
total = 16
left  = 0
```

### Iteration Table

| Index | Element | Left Sum | Right Sum | Condition |
|---:|---:|---:|---:|---|
| 0 | 2 | 0 | 14 | False |
| 1 | 3 | 2 | 11 | False |
| 2 | -1 | 5 | 12 | False |
| 3 | 8 | 4 | 4 | True |

### Middle Index Representation

```text
Index:    0   1   2   3   4
Array:   [2,  3, -1,  8,  4]
          └───────┘   ↑   ↑
             Left   Middle Right

Left Sum  = 2 + 3 - 1 = 4
Right Sum = 4
```

At index `3`, both sums are equal.

The function immediately returns the index without continuing the remaining iterations.

### Final Output

```text
3
```

---

## Why This Solution Works

The current element is subtracted from `total` before comparing both sums.

At the time of comparison:

- `left` contains the sum of all elements before the current index.
- `total` contains the sum of all elements after the current index.

Therefore, the current element is excluded from both sums.

If both sums are equal, the current index satisfies the middle index condition.

Since the array is traversed from left to right, returning immediately ensures that the leftmost valid middle index is returned.

If no index satisfies the condition, the function returns `-1`.

---

## Complexity Analysis

### Time Complexity — O(n)

- Calculating the total sum takes O(n).
- Traversing the array takes at most O(n).
- Each comparison and sum update takes O(1).

```text
O(n) + O(n) = O(n)
```

**Overall Time Complexity: O(n)**

### Space Complexity — O(1)

Only a constant number of variables are used to maintain the sums.

No additional arrays or data structures are required.

**Overall Auxiliary Space Complexity: O(1)**

---

## Approach Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Brute Force | O(n²) | O(1) |
| Prefix and Suffix Arrays | O(n) | O(n) |
| Running Sum — Final Approach | O(n) | O(1) |

The running sum approach avoids repeatedly calculating the left and right sums and does not require additional arrays.

The other approaches are included for theoretical comparison.

---

## Edge Cases

| Input | Expected Output | Reason |
|---|---:|---|
| `[5]` | 0 | Both sides are empty |
| `[0,0,0]` | 0 | Multiple valid middle indices |
| `[2,5]` | -1 | No middle index |
| `[2,1,-1]` | 0 | Middle index at the beginning |
| `[1,-1,4]` | 2 | Middle index at the end |
| `[-1,-1,0,-1,-1]` | 2 | Contains negative elements |
| `[2,3,-1,8,4]` | 3 | Middle index within the array |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 294/294 |
| Runtime | 0 ms |
| Runtime Percentile | 100.00% |
| Memory Usage | 19.25 MB |
| Memory Percentile | 21.76% |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| Submitted On | December 23, 2026 |

---

## Improvement From My Previous Problem

While solving LeetCode 724 — Find Pivot Index, I struggled with the order of the sum updates and required hints to correct my implementation.

In this problem, I was able to apply the same concept independently.

| Concept | Problem 724 | Problem 1991 |
|---|---|---|
| Running sum logic | Guided corrections | Implemented independently |
| Order of sum updates | Multiple corrections | Correct |
| Excluding the current element | Required hints | Understood |
| Final complexity | O(n), O(1) | O(n), O(1) |

This shows that I was able to remember and apply what I learned from the previous problem.

## Concepts Practised

- Array traversal
- Running sum
- Prefix and suffix sum
- Order of execution
- Early return
- Edge case handling
- Constant space optimization
- Applying previously learned patterns

## Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| 1480. Running Sum of 1D Array | Easy | Running Sum |
| 1732. Find the Highest Altitude | Easy | Prefix Sum |
| 2574. Left and Right Sum Differences | Easy | Left and Right Sum |
| 724. Find Pivot Index | Easy | Prefix and Suffix Sum |
| 1413. Minimum Value to Get Positive Step by Step Sum | Easy | Running Sum and Minimum Tracking |

---

## Problem-Solving Attribution

| Contribution | Attribution |
|---|---|
| Pattern Recognition | Independent |
| Approach | Applied a previously learned pattern |
| Core Algorithm | Self-developed implementation |
| Running Sum Logic | Independent |
| Order of Sum Updates | Independent |
| Original Code | Written independently |
| Logical Hints During This Problem | None |
| Early Return | Independently identified |
| LeetCode Submission Format | Assisted |

I identified the similarity between this problem and LeetCode 724 and implemented the running sum logic independently.

Although I received guidance while learning this pattern in the previous problem, I did not require any logical hints to implement it in this problem.

I also identified that return statements should be used instead of my local print statements. Assistance was limited to converting my existing implementation into the LeetCode submission format.

**Final Attribution:** Independent implementation of a previously learned approach, with submission formatting assistance.

---

## My Problem-Solving Experience

I solved this problem by applying the running sum pattern that I learned while solving the Find Pivot Index problem.

I did not face any difficulties in developing the main logic this time. I correctly understood when to subtract the current element, compare the sums and update the left sum.

Since both problems follow almost the same pattern, this problem helped me check whether I had understood and retained the previous solution.

## Key Learnings

- Previously learned patterns can be applied to similar problems.
- The order of sum updates is important when excluding the current element.
- Returning immediately ensures that the leftmost valid index is selected.
- Running sums can improve efficiency without requiring additional arrays.
- Repeated practice helps me understand and remember problem-solving patterns.

## Personal Takeaway

In the previous pivot index problem, I struggled with implementing the running sum approach correctly.

This time, I was able to implement the same logic independently without hints.

I still need to practise different problems involving running sums to improve my ability to apply the concept in unfamiliar situations.

## Conclusion

I successfully solved the Find the Middle Index in Array problem using the running sum approach with O(n) time complexity and O(1) auxiliary space complexity.

This problem helped me strengthen my understanding of running sums and independently apply a previously learned concept.

