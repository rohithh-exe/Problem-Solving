# LeetCode 922 — Sort Array By Parity II

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 922 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Two Pointers, Array Rearrangement |
| Status | Accepted |
| Date Solved | December 16, 2026 |
| Problem Link | [Sort Array By Parity II](https://leetcode.com/problems/sort-array-by-parity-ii/) |

## Problem Statement

Given an integer array `nums` containing an equal number of odd and even integers, rearrange the array such that every even index contains an even integer and every odd index contains an odd integer.

Return any valid arrangement satisfying these conditions.

### Follow-Up

Solve the problem in-place without allocating an additional array.

## Examples

### Example 1

```python
Input: nums = [4,2,5,7]
Output: [4,5,2,7]
```

The even indices contain even integers, and the odd indices contain odd integers.

### Example 2

```python
Input: nums = [2,3]
Output: [2,3]
```

The input already satisfies the required conditions.

### Example 3

```python
Input: nums = [3,2]
Output: [2,3]
```

Both elements must be rearranged.

## Constraints

- `2 <= nums.length <= 2 * 10^4`
- `nums.length` is even.
- `0 <= nums[i] <= 1000`
- Exactly half of the elements are even, and the remaining half are odd.

---

## Approach 1 — Array Separation and Alternating Placement

### Initial Thought Process

After solving Rearrange Array Elements by Sign and Partition Array According to Given Pivot, I recognized that this problem follows a similar array separation pattern.

Instead of separating elements based on their signs or relationship with a pivot, I needed to separate them based on their parity.

I decided to create three lists:

- `odd` to store odd integers.
- `even` to store even integers.
- `res` to store the rearranged array.

Since the number of odd and even integers is equal, I could traverse both lists simultaneously and append one even integer followed by one odd integer.

I developed this approach independently.

## Algorithm

1. Initialize three empty lists.
2. Traverse the input array.
3. Append odd integers to the `odd` list.
4. Append even integers to the `even` list.
5. Traverse both lists using the same index.
6. Append an even integer followed by an odd integer to the result.
7. Return the rearranged array.

## Python Solution

```python
class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        odd = []
        even = []
        res = []

        for i in range(len(nums)):
            if nums[i] % 2 != 0:
                odd.append(nums[i])
            else:
                even.append(nums[i])

        for i in range(len(odd)):
            res.append(even[i])
            res.append(odd[i])

        return res
```

## Dry Run — Approach 1

### Input

```python
nums = [4,2,5,7]
```

### Step 1 — Separate Elements Based on Parity

| Index | Element | Even List | Odd List |
|---:|---:|---|---|
| 0 | 4 | `[4]` | `[]` |
| 1 | 2 | `[4,2]` | `[]` |
| 2 | 5 | `[4,2]` | `[5]` |
| 3 | 7 | `[4,2]` | `[5,7]` |

After completing the first traversal:

```python
even = [4,2]
odd = [5,7]
```

### Step 2 — Combine Both Lists

| Iteration | Even Element | Odd Element | Result |
|---:|---:|---:|---|
| 0 | 4 | 5 | `[4,5]` |
| 1 | 2 | 7 | `[4,5,2,7]` |

### Final Output

```python
[4,5,2,7]
```

## Visual Representation

```text
         Original Array
           [4,2,5,7]
                |
                v
       Separate by Parity
                |
       +--------+--------+
       |                 |
       v                 v
   Even Numbers      Odd Numbers
      [4,2]             [5,7]
       |                 |
       +--------+--------+
                |
                v
       Alternate Placement
                |
                v
           [4,5,2,7]
```

## Complexity Analysis — Approach 1

Let `n` represent the length of the input array.

### Time Complexity

| Operation | Complexity |
|---|---|
| Separating odd and even elements | O(n) |
| Combining both lists | O(n/2) |
| Returning the result | O(1) |

```text
O(n + n/2)
= O(n)
```

**Final Time Complexity: O(n)**

### Space Complexity

| Data Structure | Complexity |
|---|---|
| Odd list | O(n/2) |
| Even list | O(n/2) |
| Result list | O(n) |

```text
O(n/2 + n/2 + n)
= O(n)
```

Even when excluding the returned result, the temporary lists require linear auxiliary space.

**Final Auxiliary Space Complexity: O(n)**

## Limitations

Although this solution correctly rearranges the array in linear time, it creates additional lists.

The follow-up challenge requires modifying the original array in-place using constant auxiliary space.

Therefore, I explored an alternative approach using pointers and swapping.

---

## Approach 2 — Initial In-Place Attempt

### Thought Process

I wanted to rearrange the original array directly instead of allocating additional lists.

My initial idea was to traverse the array backwards, maintain a pointer and swap elements whenever necessary.

### Initial Implementation

```python
nums = [2,3]
p = -1

for i in range(len(nums)-1,0,-1):
    if nums[i] % 2 != 0 and nums.index(nums[i]) % 2 != 0:
        p -= 1
    else:
        nums[p], nums[i] = nums[i], nums[p]

print(nums)
```

### Problems With This Approach

#### 1. Incorrect Use of `index()`

```python
nums.index(nums[i])
```

The `index()` method returns the first occurrence of a value in the array, which may not correspond to its current position when duplicate elements exist.

For example:

```python
nums = [2,2,3,3]

nums.index(nums[1])
```

This returns `0` instead of `1`.

The current index is already available through the loop variable `i`.

#### 2. Pointer Movement

Decrementing the pointer by one does not guarantee that it remains at an index of the required parity.

The algorithm needs to distinguish between even and odd positions consistently.

#### 3. Incorrect Swapping

Swapping elements without verifying that both are incorrectly positioned can disturb elements that already satisfy the requirements.

#### 4. Additional Time Complexity

Using `index()` inside a traversal introduces a possible linear search during each iteration.

Consequently, the initial implementation can require quadratic time in the worst case.

### Failing Test Case

```python
nums = [3,2]
```

Expected output:

```python
[2,3]
```

Output from the initial implementation:

```python
[3,2]
```

This occurs because the pointer and loop index refer to the same final element during the only iteration.

I realized that a reliable in-place approach requires separate tracking of even and odd indices.

---

## Approach 3 — Optimized In-Place Two Pointers

### Optimization Thought Process

After exploring the backward traversal approach, I learned how two independent pointers could be used to identify misplaced elements.

Instead of checking every index using a single pointer, the optimized approach maintains:

- `even` to track even indices.
- `odd` to track odd indices.

Each pointer advances by two positions, ensuring that it always remains at an index of the corresponding parity.

When both pointers identify incorrectly positioned elements, those elements are swapped.

I learned this optimized approach through guidance after attempting my own in-place implementation.

## Algorithm

1. Initialize `even = 0`.
2. Initialize `odd = 1`.
3. Continue while both pointers remain within the array.
4. If the element at the even index is even, advance the even pointer by two.
5. Otherwise, if the element at the odd index is odd, advance the odd pointer by two.
6. If both elements are incorrectly positioned, swap them.
7. Advance both pointers by two after a swap.
8. Return the modified original array.

## Optimized Python Solution

```python
class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:
        even = 0
        odd = 1

        while even < len(nums) and odd < len(nums):
            if nums[even] % 2 == 0:
                even += 2
            elif nums[odd] % 2 == 1:
                odd += 2
            else:
                nums[even], nums[odd] = nums[odd], nums[even]
                even += 2
                odd += 2

        return nums
```

## Dry Run — Optimized Approach

### Input

```python
nums = [4,2,5,7]
```

### Step 1 — Initialize Pointers

```python
even = 0
odd = 1
```

```text
Index:     0    1    2    3
Array:    [4,   2,   5,   7]
           ^    ^
          even odd
```

### Step 2 — Check the Even Pointer

```python
nums[0] = 4
```

The element is even and already occupies an even index.

Advance the even pointer:

```python
even = 2
```

```text
Index:     0    1    2    3
Array:    [4,   2,   5,   7]
                ^    ^
               odd  even
```

### Step 3 — Identify Misplaced Elements

```python
nums[even] = 5
nums[odd] = 2
```

The odd integer `5` occupies an even index, while the even integer `2` occupies an odd index.

Both elements are incorrectly positioned.

### Step 4 — Swap Elements

```python
nums[even], nums[odd] = nums[odd], nums[even]
```

The array becomes:

```python
nums = [4,5,2,7]
```

Advance both pointers:

```python
even = 4
odd = 3
```

### Step 5 — Terminate the Loop

The even pointer has reached the array length.

Since the input contains equal numbers of even and odd elements, correcting all even positions also guarantees that the remaining odd positions contain odd elements.

### Final Output

```python
[4,5,2,7]
```

## Pointer Movement Table

| Iteration | Even Pointer | Odd Pointer | Operation | Array |
|---:|---:|---:|---|---|
| 1 | 0 | 1 | Advance even pointer | `[4,2,5,7]` |
| 2 | 2 | 1 | Swap misplaced elements | `[4,5,2,7]` |
| End | 4 | 3 | Terminate | `[4,5,2,7]` |

## Why the Optimized Approach Works

### 1. Correct Pointer Positions

The even pointer starts at index `0` and advances by two.

Therefore, it visits only even indices.

The odd pointer starts at index `1` and advances by two, visiting only odd indices.

### 2. Correctly Positioned Elements Are Preserved

Whenever an element already satisfies its index parity, the corresponding pointer advances without modifying that element.

### 3. Each Swap Corrects Two Positions

A swap occurs only when:

- An odd integer occupies an even index.
- An even integer occupies an odd index.

Swapping these elements places both in valid positions.

### 4. Safe Loop Termination

The array contains equal numbers of odd and even integers.

Therefore, the number of misplaced odd integers at even indices always equals the number of misplaced even integers at odd indices.

When one pointer finishes processing its positions, no unmatched misplaced elements can remain.

Consequently, every index satisfies the required parity condition.

## Complexity Analysis — Optimized Approach

### Time Complexity

Each pointer advances by two positions and never moves backwards.

| Operation | Complexity |
|---|---|
| Traversing even positions | O(n/2) |
| Traversing odd positions | O(n/2) |
| Individual swap | O(1) |

The total pointer movement is bounded by the length of the array.

```text
O(n/2 + n/2)
= O(n)
```

**Final Time Complexity: O(n)**

### Space Complexity

The algorithm uses only two pointer variables and modifies the original array directly.

No additional arrays or dictionaries are created.

```text
Auxiliary Space Complexity: O(1)
```

**Final Auxiliary Space Complexity: O(1)**

## Concepts Used

### Parity Checking

```python
nums[i] % 2 == 0
```

Determines whether an integer is even.

```python
nums[i] % 2 != 0
```

Determines whether an integer is odd.

### Two Pointers

Two independent pointers allow different categories of indices to be processed without repeatedly searching the entire array.

### In-Place Swapping

```python
nums[even], nums[odd] = nums[odd], nums[even]
```

Exchanges two elements directly within the original array.

### Index-Based Traversal

```python
even += 2
odd += 2
```

Preserves the parity of each pointer throughout the traversal.

## Edge Cases

| Input | One Valid Output | Scenario |
|---|---|---|
| `[4,2,5,7]` | `[4,5,2,7]` | Mixed arrangement |
| `[2,3]` | `[2,3]` | Already valid |
| `[3,2]` | `[2,3]` | Minimum input requiring a swap |
| `[1,3,2,4]` | `[2,3,1,4]` | Grouped odd and even elements |
| `[0,1,0,1]` | `[0,1,0,1]` | Contains zeros |
| `[1,1,2,2]` | `[2,1,2,1]` | Duplicate elements |
| `[2,4,1,3]` | `[2,1,4,3]` | Even elements followed by odd elements |
| `[1,2,3,4]` | `[2,1,4,3]` | Every element initially misplaced |

Any output satisfying the required parity arrangement is valid.

---

## Submission Results — Optimized Solution

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 61/61 |
| Runtime | 9 ms |
| Runtime Beats | 39.67% |
| Memory Usage | 20.71 MB |
| Memory Beats | 54.93% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| Submission Date | December 16, 2026 |
| Submission Time | 9:51 PM |

## Comparison of Approaches

| Feature | Array Separation | Initial In-Place Attempt | Optimized Two Pointers |
|---|---|---|---|
| Time Complexity | O(n) | O(n²) worst case | O(n) |
| Auxiliary Space | O(n) | O(1) | O(1) |
| Additional Lists | Required | Not required | Not required |
| Modifies Original Array | No | Yes | Yes |
| Correctness | Correct | Incorrect | Correct |
| Meets In-Place Follow-Up | No | No | Yes |
| Implementation | Independent | Independent attempt | Guided optimization |

The original approach was developed independently, but separate LeetCode submission statistics were not recorded for it.

## Performance Analysis

The optimized solution eliminates the three additional lists used in my initial approach.

Instead of separating and merging elements, it directly corrects misplaced positions using two pointers.

This improves the auxiliary space complexity from `O(n)` to `O(1)` while maintaining linear time complexity.

Although the measured runtime percentile is not particularly high, the algorithm achieves optimal asymptotic time and auxiliary space complexity.

Runtime percentiles may vary between submissions and do not directly determine the theoretical efficiency of an algorithm.

## Comparison With Previously Solved Array Problems

| Problem | Main Concept |
|---|---|
| #283 — Move Zeroes | In-place array rearrangement |
| #26 — Remove Duplicates from Sorted Array | Two pointers |
| #2149 — Rearrange Array Elements by Sign | Array separation and alternating placement |
| #2161 — Partition Array According to Given Pivot | Stable array partitioning |
| #922 — Sort Array By Parity II | Parity-based rearrangement and two pointers |

This problem allowed me to apply the array separation technique independently while learning how the same rearrangement problem could be solved with constant auxiliary space.

## Mistakes and Observations

- My initial array separation solution was correct on the first attempt.
- My first in-place implementation did not consistently track the required index parity.
- Using `index()` was unnecessary because the loop variable already represented the current index.
- Duplicate elements can make `index()` return an unintended position.
- Advancing pointers by two preserves their index parity.
- Two incorrectly positioned elements can be corrected with a single swap.
- In-place optimization requires careful consideration of pointer movement and termination conditions.

## Key Learnings

- Independently applying previously learned array separation techniques.
- Rearranging elements according to index parity.
- Understanding the limitations of the `index()` method.
- Handling duplicate elements during array traversal.
- Implementing two pointers with different starting positions.
- Preserving index parity through fixed-step pointer movement.
- Performing in-place array modification.
- Reducing auxiliary space without increasing time complexity.
- Understanding why separate pointers simplify rearrangement problems.
- Distinguishing a correct initial solution from an optimized implementation.

## Personal Takeaway

I initially solved this problem independently using the same array separation technique that I had applied in previous array manipulation problems.

After completing the initial approach, I attempted to solve the in-place follow-up using backward traversal and swapping.

However, I faced difficulties with pointer movement and identifying incorrectly positioned elements.

Through guidance, I learned how two pointers could independently track even and odd indices and correct misplaced elements efficiently.

The optimized approach helped me understand that pointers do not always need to move one position at a time. Their movement can depend on the structure and requirements of the problem.

I still need to practice similar in-place rearrangement problems to become comfortable developing these optimized solutions independently.

## Conclusion

I solved Sort Array By Parity II using array separation and an optimized in-place two-pointer approach.

My original solution achieves `O(n)` time and `O(n)` auxiliary space, while the accepted optimized solution achieves `O(n)` time and `O(1)` auxiliary space.

This problem strengthened my understanding of core array manipulation, parity checking, pointer movement and space optimization.