# LeetCode 1588 — Sum of All Odd Length Subarrays

## Problem Information

| Information | Details |
|---|---|
| Problem Number | 1588 |
| Problem Name | Sum of All Odd Length Subarrays |
| Difficulty | Easy |
| Language | Python |
| Topic | Array |
| Pattern | Subarray Traversal / Running Sum |
| Status | Accepted |
| Date Solved | December 23, 2026 |

**Problem Link:** [Sum of All Odd Length Subarrays](https://leetcode.com/problems/sum-of-all-odd-length-subarrays/)

---

## Problem Statement

Given an array of positive integers `arr`, calculate the sum of all possible odd-length subarrays.

A subarray is a contiguous sequence of elements within an array.

Only subarrays having an odd number of elements should be considered.

## Examples

### Example 1

```text
Input: arr = [1,4,2,5,3]
Output: 58
```

Odd-length subarrays:

| Length | Subarrays | Total Sum |
|---|---|---:|
| 1 | [1], [4], [2], [5], [3] | 15 |
| 3 | [1,4,2], [4,2,5], [2,5,3] | 28 |
| 5 | [1,4,2,5,3] | 15 |

```text
Total = 15 + 28 + 15
      = 58
```

### Example 2

```text
Input: arr = [1,2]
Output: 3
```

### Example 3

```text
Input: arr = [10,11,12]
Output: 66
```

## Constraints

- `1 <= arr.length <= 100`
- `1 <= arr[i] <= 1000`

---

## My Initial Approach

Initially, I tried solving this problem using two nested loops.

My idea was to traverse the array, identify odd-length subarrays and calculate their total sum.

However, I was unable to correctly calculate the subarray length and maintain the running sum.

### Original Implementation

```python
arr = [1,4,2,5,3]
total = 0
for i in range(len(arr)):
        for j in range(len(arr)):
            if i % 2 == 1:
                total += arr[i] + arr[j]
print(total)
```

### Problems With My Initial Implementation

- I checked whether the index was odd instead of checking the subarray length.
- I started the inner loop from index `0` during every iteration.
- I added only the starting and ending elements instead of summing the entire subarray.
- I did not maintain a running sum for each subarray.

I required guidance to understand the relationship between the starting index, ending index and subarray length.

---

## Understanding Subarray Length

If `i` represents the starting index and `j` represents the ending index, the length of the subarray is:

```python
length = j - i + 1
```

For example:

```text
Array: [1,4,2,5,3]

Starting Index = 0
Ending Index   = 2

Length = 2 - 0 + 1
       = 3
```

To check whether the subarray has an odd length:

```python
if (j - i + 1) % 2 == 1:
```

---

## Final Approach — Nested Loops With Running Sum

After understanding the solution, I learned how to generate every possible subarray using two nested loops.

The outer loop selects the starting index, while the inner loop selects the ending index.

For each starting index, the current sum is initialized as zero.

During each inner iteration, the current element is added to the running sum. If the subarray length is odd, the current sum is added to the final total.

### Final Python Solution

```python
class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        total = 0

        for i in range(len(arr)):
            current = 0

            for j in range(i, len(arr)):
                current += arr[j]

                if (j - i + 1) % 2 == 1:
                    total += current

        return total
```

### Variables Used

| Variable | Purpose |
|---|---|
| `arr` | Input array |
| `total` | Stores the sum of all odd-length subarrays |
| `current` | Maintains the current subarray sum |
| `i` | Starting index |
| `j` | Ending index |

---

## Algorithm

1. Initialize `total = 0`.
2. Traverse the array using the outer loop.
3. Initialize `current = 0` for each starting index.
4. Start the inner loop from the current starting index.
5. Add `arr[j]` to `current`.
6. Calculate the subarray length using `j - i + 1`.
7. Add `current` to `total` if the length is odd.
8. Return `total` after completing both loops.

---

## Dry Run

### Input

```python
arr = [1,4,2,5,3]
```

### Initial Value

```text
total = 0
```

### Iteration Table

| i | j | Subarray | Length | Current Sum | Total |
|---:|---:|---|---:|---:|---:|
| 0 | 0 | [1] | 1 | 1 | 1 |
| 0 | 1 | [1,4] | 2 | 5 | 1 |
| 0 | 2 | [1,4,2] | 3 | 7 | 8 |
| 0 | 3 | [1,4,2,5] | 4 | 12 | 8 |
| 0 | 4 | [1,4,2,5,3] | 5 | 15 | 23 |
| 1 | 1 | [4] | 1 | 4 | 27 |
| 1 | 2 | [4,2] | 2 | 6 | 27 |
| 1 | 3 | [4,2,5] | 3 | 11 | 38 |
| 1 | 4 | [4,2,5,3] | 4 | 14 | 38 |
| 2 | 2 | [2] | 1 | 2 | 40 |
| 2 | 3 | [2,5] | 2 | 7 | 40 |
| 2 | 4 | [2,5,3] | 3 | 10 | 50 |
| 3 | 3 | [5] | 1 | 5 | 55 |
| 3 | 4 | [5,3] | 2 | 8 | 55 |
| 4 | 4 | [3] | 1 | 3 | 58 |

### Final Output

```text
58
```

---

## Why This Solution Works

Every subarray has a starting index and an ending index.

The outer loop visits every possible starting index, and the inner loop visits every valid ending index.

Therefore, every possible subarray is considered exactly once.

The running sum contains all elements between the starting and ending indices.

By checking whether `j - i + 1` is odd, only odd-length subarray sums are added to the final result.

---

## Complexity Analysis

### Time Complexity — O(n²)

The outer loop runs `n` times.

The inner loop runs from the current starting index to the end of the array.

```text
Total iterations = n + (n - 1) + ... + 1
                 = n(n + 1) / 2
```

Each iteration performs constant-time operations.

**Overall Time Complexity: O(n²)**

### Space Complexity — O(1)

Only a constant number of variables are used.

No additional arrays or data structures are created.

**Overall Auxiliary Space Complexity: O(1)**

---

## Further Optimization — Element Contribution Counting

After completing the accepted submission, I learned that this problem can also be solved mathematically using a single loop.

Instead of generating every subarray, this approach calculates how many odd-length subarrays contain each element.

### Formula

For an element at index `i`:

```python
left = i + 1
right = n - i

count = left * right
odd = (count + 1) // 2

contribution = arr[i] * odd
```

The number of starting positions is `i + 1`, and the number of ending positions is `n - i`.

Multiplying them gives the total number of subarrays containing that element.

The odd-length subarray count is half of that total, rounded up.

### Optimized Reference Solution

```python
class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        total = 0
        n = len(arr)

        for i in range(n):
            left = i + 1
            right = n - i
            count = left * right
            odd = (count + 1) // 2
            total += arr[i] * odd

        return total
```

### Dry Run of Optimized Approach

| Index | Element | Total Subarrays | Odd Subarrays | Contribution |
|---:|---:|---:|---:|---:|
| 0 | 1 | 5 | 3 | 3 |
| 1 | 4 | 8 | 4 | 16 |
| 2 | 2 | 9 | 5 | 10 |
| 3 | 5 | 8 | 4 | 20 |
| 4 | 3 | 5 | 3 | 9 |

```text
Total = 3 + 16 + 10 + 20 + 9
      = 58
```

**Time Complexity:** O(n)

**Auxiliary Space Complexity:** O(1)

**Status:** Learned as a reference after the accepted submission. Independent implementation and submission are pending.

---

## Approach Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Recalculating Every Subarray Sum | O(n³) | O(1) |
| Nested Loops With Running Sum | O(n²) | O(1) |
| Element Contribution Counting | O(n) | O(1) |

The running sum approach avoids recalculating the entire subarray sum during every iteration.

The contribution counting approach further reduces the time complexity by avoiding subarray generation completely.

---

## Edge Cases

| Input | Expected Output | Reason |
|---|---:|---|
| `[5]` | 5 | Single element |
| `[1,2]` | 3 | Only single-element subarrays |
| `[1,1,1]` | 6 | Repeated elements |
| `[10,11,12]` | 66 | Single-element and three-element subarrays |
| `[1,2,3,4]` | 25 | Even-length input array |
| `[1,4,2,5,3]` | 58 | Multiple odd subarray lengths |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 96/96 |
| Runtime | 7 ms |
| Runtime Percentile | 60.17% |
| Memory Usage | 19.30 MB |
| Memory Percentile | 22.45% |
| Time Complexity | O(n²) |
| Auxiliary Space Complexity | O(1) |
| Submitted On | December 23, 2026 |

These results belong to the nested-loop running sum solution.

---

## Mistakes I Made

| Mistake | Correction |
|---|---|
| Checked whether the index was odd | Checked whether the subarray length was odd |
| Started the inner loop from zero | Started the inner loop from `i` |
| Incorrectly calculated subarray length | Used `j - i + 1` |
| Added only two elements | Maintained the entire subarray sum |
| Failed to maintain separate subarray sums | Reset `current` for every starting index |

## Concepts Practised

- Array traversal
- Nested loops
- Subarray generation
- Running sum
- Odd and even length checking
- Starting and ending indices
- Element contribution counting
- Mathematical optimization

## Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| 1480. Running Sum of 1D Array | Easy | Running Sum |
| 1732. Find the Highest Altitude | Easy | Running Sum |
| 2574. Left and Right Sum Differences | Easy | Prefix and Suffix Sum |
| 724. Find Pivot Index | Easy | Running Sum |
| 1991. Find the Middle Index in Array | Easy | Running Sum |

---

## Problem-Solving Attribution

| Contribution | Attribution |
|---|---|
| Initial Approach | Independent attempt |
| Identifying Nested Loops | Independent |
| Calculating Subarray Length | Guided |
| Running Sum Implementation | Solution-assisted |
| Final Accepted Code | Solution-assisted |
| O(n) Mathematical Approach | Reference-assisted learning |

I independently identified that nested loops could be used to solve this problem. However, I struggled to calculate the subarray length and maintain the current subarray sum.

I required guidance and the complete solution to understand and implement the accepted approach.

The mathematical O(n) approach was learned separately after completing the accepted submission.

**Final Attribution:** Solution-assisted.

**Independent Reattempt:** Pending.

---

## My Problem-Solving Experience

I initially understood that the problem required checking multiple subarrays, but I struggled to convert that understanding into code.

I was checking whether the index was odd instead of checking the actual length of the subarray.

After understanding the starting and ending index relationship and the running sum approach, I was able to understand the provided solution and submit it successfully.

I also learned that counting the contribution of each element can reduce the time complexity further.

## Key Learnings

- A subarray must contain contiguous elements.
- The length of a subarray is calculated using `j - i + 1`.
- Nested loops can generate all possible subarrays.
- Maintaining a running sum avoids repeated calculations.
- Element contribution counting can replace nested loops in certain mathematical problems.
- An accepted solution is not always the most optimized solution.

## Personal Takeaway

I need to improve my understanding of subarray problems and how nested loops work with starting and ending indices.

Even though I had previously practised running sum problems, I struggled when the same concept was applied to subarrays.

I need to practise more problems involving subarray traversal and independently reattempt this problem.

## Conclusion

I successfully completed this problem using nested loops and running sums with O(n²) time complexity and O(1) auxiliary space complexity.

I also learned an O(n) mathematical approach using element contribution counting, which helped me understand how mathematical observations can improve algorithm efficiency.