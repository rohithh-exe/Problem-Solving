# LeetCode 2161 — Partition Array According to Given Pivot

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 2161 |
| Difficulty | Medium |
| Language | Python |
| Topics | Arrays, Partitioning, Array Manipulation |
| Status | Accepted |
| Date Solved | December 15, 2026 |
| Problem Link | [Partition Array According to Given Pivot](https://leetcode.com/problems/partition-array-according-to-given-pivot/) |

## Problem Statement

Given a zero-indexed integer array `nums` and an integer `pivot`, rearrange the array according to the following conditions:

- All elements smaller than the pivot must appear first.
- All elements equal to the pivot must appear between the smaller and greater elements.
- All elements greater than the pivot must appear last.
- The relative order of elements smaller than the pivot must be preserved.
- The relative order of elements greater than the pivot must be preserved.

Return the rearranged array.

## Examples

### Example 1

```python
Input: nums = [9,12,5,10,14,3,10], pivot = 10
Output: [9,5,3,10,10,12,14]
```

The elements smaller than the pivot are `[9,5,3]`, the elements equal to the pivot are `[10,10]`, and the elements greater than the pivot are `[12,14]`.

### Example 2

```python
Input: nums = [-3,4,3,2], pivot = 2
Output: [-3,2,4,3]
```

### Example 3

```python
Input: nums = [5,3,7,5,2], pivot = 5
Output: [3,2,5,5,7]
```

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^6 <= nums[i] <= 10^6`
- `pivot` is equal to at least one element of `nums`.

---

## Approach 1 — Array Separation and Manual Merging

### Initial Thought Process

After solving Rearrange Array Elements by Sign, I recognized that this problem could be solved using a similar array separation technique.

In the previous problem, I separated positive and negative elements into two lists. Here, I needed to separate elements into three categories based on their relationship with the pivot.

I decided to use four lists:

- `l` — Elements smaller than the pivot.
- `g` — Elements greater than the pivot.
- `p` — Elements equal to the pivot.
- `res` — Final rearranged array.

By traversing the original array sequentially and appending elements to their respective lists, I could preserve their relative order.

Finally, I combined the three lists in the required order using separate loops.

I developed this approach independently without requiring any algorithmic hints.

## Algorithm

1. Initialize four empty lists.
2. Traverse the input array.
3. If the current element is smaller than the pivot, append it to `l`.
4. If the current element is greater than the pivot, append it to `g`.
5. Otherwise, append it to `p`.
6. Traverse `l` and append its elements to `res`.
7. Traverse `p` and append its elements to `res`.
8. Traverse `g` and append its elements to `res`.
9. Return the final result.

## Python Solution

```python
class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        l = []
        g = []
        p = []
        res = []

        for i in range(len(nums)):
            if nums[i] < pivot:
                l.append(nums[i])
            elif nums[i] > pivot:
                g.append(nums[i])
            else:
                p.append(nums[i])

        for i in range(len(l)):
            res.append(l[i])

        for i in range(len(p)):
            res.append(p[i])

        for i in range(len(g)):
            res.append(g[i])

        return res
```

## Dry Run

### Input

```python
nums = [9,12,5,10,14,3,10]
pivot = 10
```

### Step 1 — Initialize Lists

```python
l = []
g = []
p = []
res = []
```

### Step 2 — Classify Elements

| Index | Element | Condition | Smaller List | Equal List | Greater List |
|---:|---:|---|---|---|---|
| 0 | 9 | 9 < 10 | `[9]` | `[]` | `[]` |
| 1 | 12 | 12 > 10 | `[9]` | `[]` | `[12]` |
| 2 | 5 | 5 < 10 | `[9,5]` | `[]` | `[12]` |
| 3 | 10 | 10 == 10 | `[9,5]` | `[10]` | `[12]` |
| 4 | 14 | 14 > 10 | `[9,5]` | `[10]` | `[12,14]` |
| 5 | 3 | 3 < 10 | `[9,5,3]` | `[10]` | `[12,14]` |
| 6 | 10 | 10 == 10 | `[9,5,3]` | `[10,10]` | `[12,14]` |

After completing the first traversal:

```python
l = [9,5,3]
p = [10,10]
g = [12,14]
```

### Step 3 — Append Smaller Elements

| Iteration | Element | Result |
|---:|---:|---|
| 0 | 9 | `[9]` |
| 1 | 5 | `[9,5]` |
| 2 | 3 | `[9,5,3]` |

### Step 4 — Append Pivot Elements

| Iteration | Element | Result |
|---:|---:|---|
| 0 | 10 | `[9,5,3,10]` |
| 1 | 10 | `[9,5,3,10,10]` |

### Step 5 — Append Greater Elements

| Iteration | Element | Result |
|---:|---:|---|
| 0 | 12 | `[9,5,3,10,10,12]` |
| 1 | 14 | `[9,5,3,10,10,12,14]` |

### Final Output

```python
[9,5,3,10,10,12,14]
```

## Visual Representation

```text
          Original Array
    [9,12,5,10,14,3,10]

               |
               v
          Pivot = 10
               |
               v
      Classify Each Element
               |
     +---------+---------+
     |         |         |
     v         v         v
   Smaller    Equal    Greater
   [9,5,3]   [10,10]   [12,14]
     |         |         |
     +---------+---------+
               |
               v
       Merge in Order
               |
               v
    [9,5,3,10,10,12,14]
```

## Complexity Analysis — Approach 1

Let `n` be the length of the input array, and let `a`, `b` and `c` represent the number of elements in the smaller, equal and greater categories respectively.

```text
a + b + c = n
```

### Time Complexity

| Operation | Complexity |
|---|---|
| Classifying all elements | O(n) |
| Appending smaller elements | O(a) |
| Appending pivot elements | O(b) |
| Appending greater elements | O(c) |

```text
O(n + a + b + c)
= O(n + n)
= O(2n)
= O(n)
```

Although the solution contains four loops, the last three loops collectively traverse exactly `n` elements.

**Final Time Complexity: O(n)**

### Space Complexity

| Data Structure | Complexity |
|---|---|
| Smaller list | O(a) |
| Equal list | O(b) |
| Greater list | O(c) |
| Result list | O(n) |

```text
O(a + b + c + n)
= O(n + n)
= O(n)
```

The auxiliary space remains linear even when excluding the returned result.

**Final Auxiliary Space Complexity: O(n)**

## Submission Results — Approach 1

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 44/44 |
| Runtime | 58 ms |
| Runtime Beats | 16.26% |
| Memory Usage | 33.52 MB |
| Memory Beats | 84.74% |
| Submission Date | December 15, 2026 |
| Submission Time | 11:24 PM |

---

## Approach 2 — Array Separation and List Concatenation

### Optimization Thought Process

After submitting my initial solution, I noticed that the three loops used to construct the final result were unnecessary.

Python supports concatenating multiple lists using the `+` operator.

Instead of manually traversing each list and appending its elements to a separate result list, I could directly concatenate the three lists in the required order.

### Previous Implementation

```python
for i in range(len(l)):
    res.append(l[i])

for i in range(len(p)):
    res.append(p[i])

for i in range(len(g)):
    res.append(g[i])

return res
```

### Improved Implementation

```python
return l + p + g
```

This simplifies the implementation without changing the original algorithm.

## Optimized Algorithm

1. Initialize three empty lists.
2. Traverse the input array.
3. Classify every element according to its relationship with the pivot.
4. Concatenate the smaller, equal and greater lists.
5. Return the resulting array.

## Optimized Python Solution

```python
class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        l = []
        g = []
        p = []

        for i in range(len(nums)):
            if nums[i] < pivot:
                l.append(nums[i])
            elif nums[i] > pivot:
                g.append(nums[i])
            else:
                p.append(nums[i])

        return l + p + g
```

## Dry Run — Optimized Approach

### Input

```python
nums = [9,12,5,10,14,3,10]
pivot = 10
```

After classification:

```python
l = [9,5,3]
p = [10,10]
g = [12,14]
```

### Step 1 — Concatenate Smaller and Equal Lists

```python
l + p
```

Result:

```python
[9,5,3,10,10]
```

### Step 2 — Concatenate the Greater List

```python
l + p + g
```

Result:

```python
[9,5,3,10,10,12,14]
```

### Final Output

```python
[9,5,3,10,10,12,14]
```

## Understanding List Concatenation

The `+` operator combines lists while maintaining the order of their elements.

For example:

```python
a = [1,2]
b = [3,4]
c = [5,6]

print(a + b + c)
```

Output:

```python
[1,2,3,4,5,6]
```

List concatenation creates new lists containing references to the elements of the original lists.

It does not sort the elements or modify their relative order.

This makes it suitable for stable array partitioning.

## Complexity Analysis — Approach 2

### Time Complexity

| Operation | Complexity |
|---|---|
| Classifying elements | O(n) |
| Concatenating smaller and equal lists | O(a + b) |
| Concatenating the greater list | O(n) |

```text
O(n + a + b + n)
= O(n)
```

Although the explicit merging loops have been removed, list concatenation still requires copying element references into new lists.

Therefore, the time complexity remains linear.

**Final Time Complexity: O(n)**

### Space Complexity

The three classification lists collectively store `n` elements.

List concatenation also creates an intermediate list and the final result.

```text
O(n + (a + b) + n)
= O(n)
```

**Final Auxiliary Space Complexity: O(n)**

The optimization improves implementation simplicity and can reduce Python-level execution overhead, but it does not improve the asymptotic complexity.

## Submission Results — Approach 2

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 44/44 |
| Runtime | 42 ms |
| Runtime Beats | 25.92% |
| Memory Usage | 33.43 MB |
| Memory Beats | 94.45% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(n) |
| Submission Date | December 15, 2026 |
| Submission Time | 11:26 PM |

---

## Comparison of Both Approaches

| Metric | Manual Merging | List Concatenation |
|---|---|---|
| Status | Accepted | Accepted |
| Test Cases Passed | 44/44 | 44/44 |
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(n) | O(n) |
| Runtime | 58 ms | 42 ms |
| Runtime Beats | 16.26% | 25.92% |
| Memory Usage | 33.52 MB | 33.43 MB |
| Memory Beats | 84.74% | 94.45% |
| Explicit Loops | 4 | 1 |
| Implementation | Longer | Simpler |

## Performance Improvement

### Runtime Reduction

```text
Original runtime = 58 ms
Optimized runtime = 42 ms

Reduction = 58 - 42
          = 16 ms

Percentage reduction = (16 / 58) × 100
                     = 27.59%
```

The optimized submission recorded approximately **27.59% lower runtime**.

### Memory Reduction

```text
Original memory = 33.52 MB
Optimized memory = 33.43 MB

Reduction = 0.09 MB
```

The measured memory usage decreased slightly, while the memory percentile improved from 84.74% to 94.45%.

These measurements represent the two recorded submissions. LeetCode runtime and memory measurements may vary between executions.

## Performance Analysis

Both implementations achieve the same theoretical time and space complexities.

However, the second implementation replaces explicit Python-level merging loops with built-in list concatenation.

Python's built-in list operations can perform these operations more efficiently than repeatedly appending elements through explicit loops.

The improved runtime demonstrates that optimization is not limited to changing Big-O complexity. Simplifying implementation and reducing execution overhead can also improve practical performance.

---

## Why Both Approaches Work

### 1. Correct Classification

Every element satisfies exactly one of the following conditions:

```python
nums[i] < pivot
nums[i] == pivot
nums[i] > pivot
```

Therefore, every element is placed into exactly one category.

### 2. Relative Order Preservation

The original array is traversed from left to right.

Elements are appended to their respective lists in the order in which they appear.

Since neither approach sorts or swaps the elements within these lists, their relative order remains unchanged.

### 3. Correct Partition Order

The three categories are combined in the following order:

```text
Smaller elements → Equal elements → Greater elements
```

This satisfies the required partition arrangement.

### 4. Completeness

Every input element is stored exactly once across the three lists.

Both merging methods include every element from each list.

Therefore, the final result contains all the original elements without adding or losing any values.

## Concepts Used

### Array Traversal

Traversing the original array using indices allows every element to be processed sequentially.

### Conditional Classification

```python
if nums[i] < pivot:
    l.append(nums[i])
elif nums[i] > pivot:
    g.append(nums[i])
else:
    p.append(nums[i])
```

This separates elements into mutually exclusive categories.

### Stable Partitioning

Stable partitioning rearranges elements into groups while preserving their original relative order within each group.

This is the main algorithmic concept used in both solutions.

### List Concatenation

```python
return l + p + g
```

Combines multiple lists while maintaining their internal element order.

### Sequential Loop Complexity

Multiple sequential loops do not automatically produce quadratic complexity.

Their individual complexities must be added rather than multiplied.

## Edge Cases

| Input | Pivot | Expected Output |
|---|---:|---|
| `[9,12,5,10,14,3,10]` | 10 | `[9,5,3,10,10,12,14]` |
| `[-3,4,3,2]` | 2 | `[-3,2,4,3]` |
| `[2,2,2]` | 2 | `[2,2,2]` |
| `[5]` | 5 | `[5]` |
| `[3,2,1]` | 2 | `[1,2,3]` |
| `[1,2,3,4]` | 1 | `[1,2,3,4]` |
| `[4,3,2,1]` | 4 | `[3,2,1,4]` |
| `[5,3,7,5,2]` | 5 | `[3,2,5,5,7]` |
| `[-1,-5,-3,-2]` | -3 | `[-5,-3,-1,-2]` |
| `[0,-1,1,0]` | 0 | `[-1,0,0,1]` |

Both approaches handle empty classification lists naturally, including cases where the pivot is the minimum or maximum element.

## Mistakes and Observations

My initial solution was correct on the first attempt and did not require logical corrections.

However, I identified an opportunity to simplify the implementation by replacing three explicit merging loops with list concatenation.

This taught me that a correct solution can still contain unnecessary operations or implementation complexity, even when its theoretical time complexity is already optimal.

I also correctly analyzed the time and space complexities of my initial solution as `O(n)`.

## Comparison With LeetCode 2149

| Feature | Rearrange Array Elements by Sign | Partition Array According to Given Pivot |
|---|---|---|
| Difficulty | Medium | Medium |
| Classification | Positive and negative | Smaller, equal and greater |
| Number of Groups | 2 | 3 |
| Relative Order Preserved | Yes | Yes |
| Combination Method | Alternating elements | Sequential concatenation |
| Time Complexity | O(n) | O(n) |
| Auxiliary Space | O(n) | O(n) |

Both problems use the same fundamental array separation pattern but require different methods of combining the resulting groups.

## Key Learnings

- Independently applying a previously learned array manipulation pattern.
- Understanding stable array partitioning.
- Classifying elements into multiple categories.
- Preserving relative order without sorting.
- Combining arrays using manual traversal and list concatenation.
- Analyzing multiple sequential loops correctly.
- Recognizing unnecessary implementation overhead.
- Improving practical performance without changing asymptotic complexity.
- Solving Medium-level problems using fundamental array operations.
- Developing solutions without dictionaries or hash tables.

## Personal Takeaway

After completing Rearrange Array Elements by Sign, I was able to recognize and independently apply a similar technique to this problem.

Unlike some of my earlier Medium problems, I did not require hints to develop the algorithm or implement the solution.

My first approach was accepted, and I further simplified the implementation using list concatenation.

The second submission achieved a lower measured runtime while maintaining the same linear time and space complexities.

This problem helped me strengthen my understanding of core array manipulation and demonstrated the importance of applying previously learned patterns to new problems independently.

## Conclusion

I solved Partition Array According to Given Pivot using two implementations of stable array partitioning.

The initial implementation manually merged three separate lists, while the improved implementation used Python list concatenation.

Both solutions achieve `O(n)` time complexity and `O(n)` auxiliary space complexity.

The improved implementation reduced the recorded runtime from 58 ms to 42 ms while simplifying the code.

This problem strengthened my understanding of array traversal, conditional classification, stable partitioning and practical optimization.