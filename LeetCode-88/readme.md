# LeetCode 88 — Merge Sorted Array

**Difficulty:** Easy  
**Topics:** Array, Two Pointers, Sorting  
**Problem Link:** https://leetcode.com/problems/merge-sorted-array/

## Problem Description

You are given two integer arrays, `nums1` and `nums2`, sorted in non-decreasing order, along with two integers, `m` and `n`.

- `m` represents the number of valid elements in `nums1`.
- `n` represents the number of elements in `nums2`.
- `nums1` has a total length of `m + n`, with additional positions reserved for the elements of `nums2`.

The task is to merge both arrays into a single sorted array.

The final result must be stored inside the original `nums1` array. The function should not return anything.

### Example 1

**Input:**

```python
nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3
```

**Expected result:**

```python
nums1 = [1, 2, 2, 3, 5, 6]
```

### Example 2

**Input:**

```python
nums1 = [1]
m = 1
nums2 = []
n = 0
```

**Expected result:**

```python
nums1 = [1]
```

### Example 3

**Input:**

```python
nums1 = [0]
m = 0
nums2 = [1]
n = 1
```

**Expected result:**

```python
nums1 = [1]
```

---

## My Problem-Solving Journey

### Attempt 1 — Create a New List and Sort It

Initially, I found the problem difficult because I was not confident with merging two sorted arrays.

Instead of trying to implement the optimized algorithm immediately, I developed a simpler approach.

My idea was:

1. Create an empty list.
2. Copy the first `m` valid elements from `nums1`.
3. Append all `n` elements from `nums2`.
4. Sort the combined list.

**My initial code:**

```python
nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3

nums = []

for i in range(m):
    nums.append(nums1[i])

for j in range(n):
    nums.append(nums2[j])

print(sorted(nums))
```

**Output:**

```python
[1, 2, 2, 3, 5, 6]
```

The algorithm correctly produced the sorted values.

However, it did not satisfy the complete LeetCode requirement because the original `nums1` array was not modified.

### Attempt 2 — Reassigning nums1

I then tried assigning the sorted list directly to `nums1`.

```python
nums1 = sorted(nums)
```

This produced the expected values locally, but it did not modify the original list object passed into the function.

**What I learned:**

In Python, assigning a new list to a variable is different from modifying an existing list.

For example:

```python
a = [1, 2, 3]
b = a

a = [4, 5, 6]

print(a)  # [4, 5, 6]
print(b)  # [1, 2, 3]
```

The variable `a` now refers to a different list, while `b` still refers to the original list.

LeetCode requires the original `nums1` list to be modified.

### Attempt 3 — Learning Slice Assignment

With guidance, I learned about Python's slice assignment.

```python
a = [1, 2, 3]
b = a

a[:] = [4, 5, 6]

print(a)  # [4, 5, 6]
print(b)  # [4, 5, 6]
```

Unlike normal reassignment, `a[:] = ...` replaces the contents of the existing list.

I applied this concept to `nums1`:

```python
nums1[:] = nums1[:m]
```

This removes the reserved positions while preserving the original list object.

I then appended the elements from `nums2`.

Initially, I used `print(sorted(nums1))`, but that only printed a new sorted list.

I learned that `nums1.sort()` sorts the existing list in-place.

After making this change, my solution was accepted.

---

## My Final Accepted Solution

```python
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        nums1[:] = nums1[:m]

        for j in range(n):
            nums1.append(nums2[j])

        nums1.sort()
```

## Explanation of My Solution

**Step 1 — Keep the valid elements**

```python
nums1[:] = nums1[:m]
```

Only the first `m` elements of `nums1` are valid input elements.

Slice assignment replaces the contents of the original list with those elements.

**Step 2 — Append elements from nums2**

```python
for j in range(n):
    nums1.append(nums2[j])
```

This adds all valid elements from `nums2` to `nums1`.

**Step 3 — Sort the combined list**

```python
nums1.sort()
```

This sorts the existing list in ascending order without replacing the original list object.

The function does not return anything.

---

## Dry Run of My Solution

**Input:**

```python
nums1 = [1, 2, 3, 0, 0, 0]
nums2 = [2, 5, 6]
m = 3
n = 3
```

| Step | Operation | nums1 |
|---|---|---|
| 1 | Initial array | [1, 2, 3, 0, 0, 0] |
| 2 | Keep first `m` elements | [1, 2, 3] |
| 3 | Append 2 | [1, 2, 3, 2] |
| 4 | Append 5 | [1, 2, 3, 2, 5] |
| 5 | Append 6 | [1, 2, 3, 2, 5, 6] |
| 6 | Sort in-place | [1, 2, 2, 3, 5, 6] |

**Final result:**

```python
nums1 = [1, 2, 2, 3, 5, 6]
```

## Complexity Analysis — My Solution

Let `N = m + n`.

### Time Complexity: O((m + n) log(m + n))

- Copying the first `m` elements takes O(m).
- Appending `n` elements takes O(n) overall.
- Sorting the combined list takes O((m + n) log(m + n)) in the worst case.

Therefore, the overall worst-case time complexity is:

**O((m + n) log(m + n))**

### Auxiliary Space Complexity: O(m + n)

Slicing creates a temporary list containing `m` elements.

Python's sorting implementation can also use additional temporary memory.

Therefore, the worst-case auxiliary space complexity is:

**O(m + n)**

Although the original list object is modified, this solution is not constant-extra-space.

---

## Optimized Alternative — Three Pointers

After my solution was accepted, I learned that the problem can also be solved using three pointers.

The optimized algorithm merges the arrays from right to left.

This avoids overwriting valid elements in `nums1` that have not yet been processed.

### Optimized Python Solution

```python
class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        i = m - 1
        j = n - 1
        k = m + n - 1

        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[k] = nums1[i]
                i -= 1
            else:
                nums1[k] = nums2[j]
                j -= 1

            k -= 1
```

### Pointer Roles

- `i` points to the last unprocessed valid element in `nums1`.
- `j` points to the last unprocessed element in `nums2`.
- `k` points to the position where the next largest element should be placed.

At each step, the algorithm compares the elements at `i` and `j`, then places the larger one at position `k`.

The corresponding pointer moves backward.

When all elements from `nums2` have been placed, the merge is complete.

### Optimized Complexity

**Time Complexity: O(m + n)**

Each element is processed at most once.

**Auxiliary Space Complexity: O(1)**

Only three pointer variables are required.

**Note:** I learned this optimized solution after completing my own approach. I have not yet independently implemented or mastered the three-pointer technique.

---

## Comparison of Approaches

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| My append-and-sort approach | O((m+n) log(m+n)) | O(m+n) |
| Optimized three-pointer approach | O(m+n) | O(1) |

Both approaches modify the original `nums1` list and satisfy the LeetCode requirements.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 63 / 63 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory | 19.09 MB |
| Memory Beats | 92.98% |
| Submitted Language | Python 3 |

*The runtime and memory percentiles are LeetCode measurements from this submission. They do not determine the algorithm's asymptotic complexity.*

---

## What I Learned

1. How to combine elements from two arrays.
2. How to use `m` and `n` to identify valid elements.
3. The difference between variable reassignment and in-place modification.
4. How Python slice assignment (`[:]`) works.
5. The difference between `sorted()` and `.sort()`.
6. How to develop a correct brute-force approach before optimization.
7. Why merging sorted arrays from the end can avoid overwriting elements.
8. How to compare O(N log N) and O(N) approaches.

## Personal Reflection

This problem initially felt difficult because I was still developing confidence with two-pointer techniques.

Instead of copying the optimized solution, I independently developed an approach using an additional list and sorting.

My initial logic produced the correct sorted values, but I needed guidance to understand how to modify the original list in-place.

After learning slice assignment and in-place sorting, I corrected my implementation and passed all 63 test cases.

I then studied the optimized three-pointer solution, but I have not mastered that technique yet.

**Solution classification: Independently developed algorithm idea with guided implementation corrections.**

My next learning priority is to strengthen two-pointer fundamentals and become more confident implementing unfamiliar algorithms independently.