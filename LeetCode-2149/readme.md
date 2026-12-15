# LeetCode 2149 — Rearrange Array Elements by Sign

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 2149 |
| Difficulty | Medium |
| Language | Python |
| Topics | Arrays, Traversal, Array Rearrangement |
| Status | Accepted |
| Date Solved | December 15, 2026 |
| Problem Link | [Rearrange Array Elements by Sign](https://leetcode.com/problems/rearrange-array-elements-by-sign/) |

## Problem Statement

Given a zero-indexed integer array `nums` of even length containing an equal number of positive and negative integers, rearrange the elements according to the following conditions:

- Every consecutive pair of integers must have opposite signs.
- The relative order of positive integers must be preserved.
- The relative order of negative integers must be preserved.
- The rearranged array must begin with a positive integer.

Return the rearranged array.

It is not necessary to modify the original array in-place.

## Examples

### Example 1

```python
Input: nums = [3,1,-2,-5,2,-4]
Output: [3,-2,1,-5,2,-4]
```

The positive elements appear in the order `3, 1, 2`, and the negative elements appear in the order `-2, -5, -4`.

Both relative orders are preserved in the output.

### Example 2

```python
Input: nums = [-1,1]
Output: [1,-1]
```

### Example 3

```python
Input: nums = [1,2,-3,-4]
Output: [1,-3,2,-4]
```

## Constraints

- `2 <= nums.length <= 2 * 10^5`
- `nums.length` is even.
- `1 <= abs(nums[i]) <= 10^5`
- The array contains an equal number of positive and negative integers.

---

## Initial Approach — In-Place Rearrangement

### Initial Thought Process

My initial idea was to rearrange the elements directly inside the original array without creating additional lists.

I attempted to maintain a pointer and swap positive and negative elements into their required positions.

### Initial Implementation

```python
nums = [3,1,-2,-5,2,-4]
p = 0

for i in range(len(nums)):
    if nums[i] > 0:
        p += 1
    elif nums[i] < 0:
        nums[p], nums[i] = nums[i], nums[p]

print(nums)
```

### Problem With This Approach

The pointer does not consistently represent the required alternating position.

Additionally, swapping elements can disturb the original relative order of positive and negative integers.

For the sample input, this implementation produces:

```python
[3,1,-5,-4,2,-2]
```

Expected output:

```python
[3,-2,1,-5,2,-4]
```

I explored whether an in-place solution was possible before moving to an approach using additional arrays.

An in-place solution can be implemented using element shifting while preserving relative order. However, a straightforward shifting-based implementation requires quadratic time in the worst case.

Since the problem does not require in-place modification, I proceeded with a linear-time approach.

---

## Final Approach — Separate and Merge

### Thought Process

After considering the in-place approach, I received a suggestion to separate positive and negative elements.

I then independently implemented the remaining logic using three lists:

- `p` to store positive elements.
- `n` to store negative elements.
- `output` to store the final rearranged array.

Since the input contains an equal number of positive and negative elements, both lists will have the same length.

By appending one positive element followed by one negative element during each iteration, I can create the required alternating arrangement.

The original relative order is automatically preserved because elements are appended in the order in which they appear in the input.

## Algorithm

1. Initialize three empty lists: `p`, `n` and `output`.
2. Traverse the original array.
3. If the current element is positive, append it to `p`.
4. If the current element is negative, append it to `n`.
5. Traverse both lists using the same index.
6. Append the positive element at the current index to `output`.
7. Append the negative element at the same index to `output`.
8. Repeat until all elements have been processed.
9. Return `output`.

## Python Solution

```python
class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        p = []
        n = []
        output = []
        for i in range(len(nums)):
            if nums[i] > 0:
                p.append(nums[i])
            elif nums[i] < 0:
                n.append(nums[i])
        for i in range(len(p)):
            output.append(p[i])
            output.append(n[i])
        return output
```

## Dry Run

### Input

```python
nums = [3,1,-2,-5,2,-4]
```

### Step 1 — Initialize Lists

```python
p = []
n = []
output = []
```

### Step 2 — Separate Positive and Negative Elements

| Index | Current Element | Positive List | Negative List |
|---:|---:|---|---|
| 0 | 3 | `[3]` | `[]` |
| 1 | 1 | `[3,1]` | `[]` |
| 2 | -2 | `[3,1]` | `[-2]` |
| 3 | -5 | `[3,1]` | `[-2,-5]` |
| 4 | 2 | `[3,1,2]` | `[-2,-5]` |
| 5 | -4 | `[3,1,2]` | `[-2,-5,-4]` |

After completing the first traversal:

```python
p = [3,1,2]
n = [-2,-5,-4]
```

Both lists contain three elements, and their original relative orders are preserved.

### Step 3 — Combine Both Lists

The second loop executes three times.

| Iteration | Positive Element | Negative Element | Output |
|---:|---:|---:|---|
| 0 | 3 | -2 | `[3,-2]` |
| 1 | 1 | -5 | `[3,-2,1,-5]` |
| 2 | 2 | -4 | `[3,-2,1,-5,2,-4]` |

### Step 4 — Return the Result

```python
return output
```

### Final Output

```python
[3,-2,1,-5,2,-4]
```

## Visual Representation

```text
          Original Array
    [3, 1, -2, -5, 2, -4]
                |
                v
      Separate Based on Sign
                |
       +--------+--------+
       |                 |
       v                 v
 Positive Elements   Negative Elements
    [3, 1, 2]          [-2, -5, -4]
       |                 |
       +--------+--------+
                |
                v
        Alternate Selection

        p[0] = 3
        n[0] = -2

        p[1] = 1
        n[1] = -5

        p[2] = 2
        n[2] = -4

                |
                v
          Final Output
    [3, -2, 1, -5, 2, -4]
```

## Concepts Used

### 1. Array Traversal

```python
for i in range(len(nums)):
```

Traverses every element of the original array using its index.

### 2. Conditional Classification

```python
if nums[i] > 0:
    p.append(nums[i])
elif nums[i] < 0:
    n.append(nums[i])
```

Separates elements based on their signs.

### 3. Preserving Relative Order

Appending elements during sequential traversal ensures that their original order is maintained.

For example:

```python
nums = [3,1,-2,-5,2,-4]

p = [3,1,2]
n = [-2,-5,-4]
```

The positive and negative elements appear in their original relative order.

### 4. Parallel Array Traversal

```python
for i in range(len(p)):
    output.append(p[i])
    output.append(n[i])
```

Both lists are accessed using the same index.

Since their lengths are guaranteed to be equal, there is no risk of accessing an invalid index.

### 5. Alternating Element Placement

Appending a positive element before a negative element during each iteration ensures that the output starts with a positive integer and maintains alternating signs.

## Why This Approach Works

### Alternating Signs

Every iteration appends exactly one positive element followed by one negative element.

Therefore, every adjacent pair has opposite signs.

### Relative Order Preservation

The positive and negative lists are constructed by traversing the original array from left to right.

No sorting or swapping takes place within these lists.

Therefore, the relative order of both groups remains unchanged.

### Completeness

The input contains an equal number of positive and negative elements.

Every element is added to exactly one of the two lists, and every element from both lists is appended to the output exactly once.

Therefore, the resulting array contains all the original elements and satisfies every requirement.

---

## Complexity Analysis

Let `N` represent the length of the input array.

### Time Complexity

| Operation | Complexity |
|---|---|
| Separating positive and negative elements | O(N) |
| Combining both lists | O(N/2) |
| Returning the output | O(1) |

Since both positive and negative lists contain exactly `N/2` elements, the second loop executes `N/2` times.

Each iteration performs two append operations.

The total time complexity is:

```text
O(N + N/2)
= O(3N/2)
= O(N)
```

**Final Time Complexity: O(N)**

Every element must be processed to construct the rearranged array, so the solution achieves asymptotically optimal time complexity.

### Space Complexity

| Data Structure | Space Complexity |
|---|---|
| Positive list `p` | O(N/2) |
| Negative list `n` | O(N/2) |
| Result list `output` | O(N) |

Total additional storage:

```text
O(N/2 + N/2 + N)
= O(2N)
= O(N)
```

Even when excluding the returned output array, the two temporary lists collectively require linear auxiliary space.

**Final Auxiliary Space Complexity: O(N)**

### Best and Worst Cases

| Case | Time Complexity | Auxiliary Space |
|---|---|---|
| Best case | O(N) | O(N) |
| Average case | O(N) | O(N) |
| Worst case | O(N) | O(N) |

The implementation performs both traversals regardless of the original arrangement.

## Test Cases

| Input | Expected Output | Scenario |
|---|---|---|
| `[3,1,-2,-5,2,-4]` | `[3,-2,1,-5,2,-4]` | Mixed elements |
| `[-1,1]` | `[1,-1]` | Minimum input length |
| `[1,-1]` | `[1,-1]` | Already arranged |
| `[1,2,-3,-4]` | `[1,-3,2,-4]` | Positive elements followed by negatives |
| `[-3,-2,1,4]` | `[1,-3,4,-2]` | Negative elements followed by positives |
| `[1,-2,3,-4]` | `[1,-2,3,-4]` | Alternating input |
| `[5,5,-2,-2]` | `[5,-2,5,-2]` | Duplicate values |
| `[-4,-3,-2,1,2,3]` | `[1,-4,2,-3,3,-2]` | Larger grouped input |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 133/133 |
| Runtime | 66 ms |
| Runtime Beats | 25.00% |
| Memory Usage | 45.90 MB |
| Memory Beats | 10.87% |
| Language | Python 3 |
| Time Complexity | O(N) |
| Auxiliary Space Complexity | O(N) |
| Submission Date | December 15, 2026 |
| Submission Time | 10:43 PM |

## Performance Analysis

The submitted solution achieves linear time complexity, but it uses three separate lists.

Although the two temporary lists simplify the rearrangement process, they introduce additional memory allocation and append operations.

This could contribute to the relatively low measured memory and runtime percentiles.

However, the solution remains asymptotically optimal in time and satisfies all problem requirements.

## Time–Space Trade-Off

| Approach | Time Complexity | Auxiliary Space | Status |
|---|---|---|---|
| Initial in-place swapping | O(N) | O(1) | Incorrect |
| In-place shifting | O(N²) worst case | O(1) | Explored conceptually |
| Separate and merge | O(N) | O(N) | Accepted |
| Direct placement into output | O(N) | O(1), excluding output | Possible improvement |

This problem helped me understand that minimizing space does not necessarily produce the most suitable algorithm.

Preserving relative order makes straightforward in-place swapping more challenging, while additional storage simplifies the implementation.

## Possible Improvements

The temporary positive and negative lists could potentially be eliminated by placing elements directly into their required positions in a preallocated output array.

Positive elements would occupy even indices, while negative elements would occupy odd indices.

This would maintain linear time complexity while reducing auxiliary memory usage, excluding the returned array.

I have not implemented or benchmarked this alternative yet.

## Key Learnings

- Solving Medium-level problems using fundamental array operations.
- Separating elements based on conditions.
- Preserving relative order during array rearrangement.
- Combining two arrays using parallel traversal.
- Understanding the limitations of in-place swapping.
- Recognizing time–space trade-offs.
- Analyzing multiple sequential loops.
- Calculating auxiliary space across multiple data structures.
- Recognizing when additional memory simplifies an algorithm.
- Solving array problems without dictionaries or hash tables.

## Personal Takeaway

My initial objective was to solve this problem in-place using swapping and pointer manipulation.

Although the initial implementation was unsuccessful, exploring this approach helped me understand the difficulty of preserving relative order while rearranging elements.

After considering an alternative approach involving separate positive and negative lists, I independently implemented the complete working solution and correctly analyzed its time and space complexities.

Unlike my previous Medium problems, which primarily involved dictionaries and bucket sort, this problem focused entirely on fundamental array traversal, indexing and manipulation.

It helped me return to core array concepts and strengthen my ability to combine basic operations into a complete Medium-level solution.

## Conclusion

I solved Rearrange Array Elements by Sign using a separation and merging approach.

The accepted solution achieves `O(N)` time complexity and `O(N)` auxiliary space complexity while preserving the relative order of positive and negative elements.

This problem strengthened my understanding of array manipulation, sequential traversal, relative order preservation and algorithmic time–space trade-offs.