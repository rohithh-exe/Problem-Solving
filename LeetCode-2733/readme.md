# LeetCode 2733 — Neither Minimum nor Maximum

**Difficulty:** Easy  
**Topics:** Array, Sorting, Maximum and Minimum Tracking  
**Language:** Python 3  
**Status:** Accepted  
**Problem Link:** [LeetCode #2733](https://leetcode.com/problems/neither-minimum-nor-maximum/)

---

## Problem Description

Given an integer array `nums` containing distinct positive integers, return any element that is neither the minimum nor the maximum element of the array.

If no such element exists, return `-1`.

The returned element does not need to be unique among the possible answers. Any element satisfying the condition is valid.

### Example 1

**Input:**

```python
nums = [3, 2, 1, 4]
```

**Output:**

```text
2
```

**Explanation:**

- Minimum element: `1`
- Maximum element: `4`
- Valid answers: `2` and `3`

Either `2` or `3` can be returned.

### Example 2

**Input:**

```python
nums = [1, 2]
```

**Output:**

```text
-1
```

**Explanation:**

Every element is either the minimum or the maximum. Therefore, no valid element exists.

### Example 3

**Input:**

```python
nums = [2, 1, 3]
```

**Output:**

```text
2
```

**Explanation:**

The element `2` is neither the minimum nor the maximum.

### Constraints

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`
- All elements in `nums` are distinct.

---

## Approach 1 — Maximum and Minimum Tracking

### Initial Idea

The most direct approach is to identify the minimum and maximum elements of the array and then find an element that is different from both.

Instead of sorting the entire array, I used a linear traversal to track the minimum and maximum values.

This reduces the worst-case time complexity from O(n log n) to O(n) while maintaining constant auxiliary space.

### Algorithm

1. Initialize `minimum` and `maximum` with the first element of the array.
2. Initialize `result` to `-1`.
3. Traverse the array.
4. Update `minimum` whenever a smaller element is encountered.
5. Update `maximum` whenever a greater element is encountered.
6. Traverse the array again.
7. Find an element that is neither the minimum nor the maximum.
8. Store the valid element in `result`.
9. Return `result`.

### Python Solution — Original Accepted Approach

```python
class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        minimum = nums[0]
        maximum = nums[0]
        result = -1

        for i in range(len(nums)):
            if nums[i] < minimum:
                minimum = nums[i]

            if nums[i] > maximum:
                maximum = nums[i]

        for i in range(len(nums)):
            if nums[i] != minimum and nums[i] != maximum:
                result = nums[i]

        return result
```

**Submission Status: Accepted — 9558 / 9558 test cases passed**

---

## Step-by-Step Explanation

### Step 1 — Initialize Tracking Variables

```python
minimum = nums[0]
maximum = nums[0]
result = -1
```

The first element is used as the initial minimum and maximum.

This provides a valid starting point without assuming any particular value in the input.

The variable `result` is initialized to `-1` so that the algorithm automatically returns the required result when no valid element exists.

### Step 2 — Find the Minimum Element

```python
if nums[i] < minimum:
    minimum = nums[i]
```

Whenever the current element is smaller than the previously recorded minimum, the minimum is updated.

### Step 3 — Find the Maximum Element

```python
if nums[i] > maximum:
    maximum = nums[i]
```

Whenever the current element is greater than the previously recorded maximum, the maximum is updated.

After completing the first traversal, both extreme values are known.

### Step 4 — Identify a Valid Element

```python
if nums[i] != minimum and nums[i] != maximum:
    result = nums[i]
```

The second traversal checks whether each element is different from both extreme values.

The logical `and` operator ensures that both conditions must be satisfied.

### Step 5 — Return the Result

```python
return result
```

If a valid element was found, it is returned.

Otherwise, the initial value `-1` is returned.

---

## Dry Run — Approach 1

**Input:**

```python
nums = [3, 2, 1, 4]
```

### Initialization

```text
minimum = 3
maximum = 3
result = -1
```

### First Traversal — Find Minimum and Maximum

| Index | Current Element | Minimum | Maximum |
|---:|---:|---:|---:|
| Initial | — | 3 | 3 |
| 0 | 3 | 3 | 3 |
| 1 | 2 | 2 | 3 |
| 2 | 1 | 1 | 3 |
| 3 | 4 | 1 | 4 |

After the first traversal:

```text
minimum = 1
maximum = 4
```

### Second Traversal — Find a Valid Element

| Index | Element | Not Minimum? | Not Maximum? | Result |
|---:|---:|---|---|---:|
| 0 | 3 | True | True | 3 |
| 1 | 2 | True | True | 2 |
| 2 | 1 | False | True | 2 |
| 3 | 4 | True | False | 2 |

### Final Output

```text
2
```

The value `2` satisfies both required conditions.

---

## Debugging Experience

### Incorrect First-Element Initialization

During the initial implementation, I initialized the tracking variables using:

```python
minimum = nums[1]
maximum = nums[1]
```

Although this works for arrays containing at least two elements, it fails for a single-element array.

### Failing Test Case

```python
nums = [7]
```

**Expected Output:**

```text
-1
```

**Actual Result:**

```text
IndexError: list index out of range
```

### Reason for the Error

Python uses zero-based indexing.

| Element Position | Index |
|---|---:|
| First element | 0 |
| Second element | 1 |
| Third element | 2 |

For a single-element array, index `0` is the only valid index.

### Corrected Implementation

```python
minimum = nums[0]
maximum = nums[0]
```

Since the input is guaranteed to contain at least one element, this initialization is safe.

### Lesson Learned

Array initialization must consider the smallest valid input size.

When initializing tracking variables with the first element, use index `0`, not index `1`.

---

## Complexity Analysis — Approach 1

Let `n` represent the number of elements in `nums`.

### Time Complexity — O(n)

The algorithm contains two separate loops.

The first loop visits all `n` elements to identify the minimum and maximum.

```text
First traversal = O(n)
```

The second loop visits all `n` elements to identify a valid answer.

```text
Second traversal = O(n)
```

The loops execute consecutively rather than being nested.

```text
Total time = O(n) + O(n)
           = O(2n)
           = O(n)
```

Constant factors are ignored in asymptotic complexity analysis.

**Final Time Complexity: O(n)**

### Auxiliary Space Complexity — O(1)

The algorithm uses a fixed number of variables:

- `minimum`
- `maximum`
- `result`
- Loop index `i`

No additional array or data structure proportional to the input size is created.

**Final Auxiliary Space Complexity: O(1)**

---

## Potential Improvement to Approach 1

The original implementation continues traversing the array even after identifying a valid answer.

Since the problem accepts any element that satisfies the condition, the algorithm can return immediately.

```python
class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        minimum = nums[0]
        maximum = nums[0]

        for i in range(len(nums)):
            if nums[i] < minimum:
                minimum = nums[i]

            if nums[i] > maximum:
                maximum = nums[i]

        for i in range(len(nums)):
            if nums[i] != minimum and nums[i] != maximum:
                return nums[i]

        return -1
```

This improvement avoids unnecessary iterations during the second traversal.

However, the first traversal still processes the entire array.

**Time Complexity:** O(n)  
**Auxiliary Space Complexity:** O(1)

---

## Approach 2 — Constant-Time Optimization

### Key Observation

The problem does not require finding the actual minimum and maximum elements.

It only requires returning an element that is neither of them.

Because all elements are distinct, consider any three elements from the array.

Suppose these elements are arranged in ascending order:

```text
a < b < c
```

The middle element `b` has:

- At least one element smaller than itself: `a`.
- At least one element greater than itself: `c`.

Therefore, `b` cannot be the minimum or maximum of the entire array.

This remains true regardless of the values of the remaining elements.

As a result, examining only three elements is sufficient to guarantee a valid answer.

### Example

Consider the following array:

```python
nums = [9, 3, 7, 1, 4, 2]
```

Instead of processing the entire array, consider only:

```python
[9, 3, 7]
```

Sort these three elements:

```python
[3, 7, 9]
```

The middle value is `7`.

We already know:

```text
3 < 7 < 9
```

Therefore, `7` is guaranteed to be neither the global minimum nor the global maximum.

The remaining elements do not need to be examined.

---

## Algorithm — Constant-Time Approach

1. Check whether the array contains fewer than three elements.
2. If so, return `-1`.
3. Extract the first three elements using Python slicing.
4. Sort these three elements in ascending order.
5. Return the middle element at index `1`.

### Python Solution — Optimized Approach

```python
class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        if len(nums) < 3:
            return -1

        nums = sorted(nums[:3])
        return nums[1]
```

---

## Step-by-Step Explanation — Approach 2

### Step 1 — Handle Small Arrays

```python
if len(nums) < 3:
    return -1
```

An array containing one or two distinct elements cannot contain an element that is neither its minimum nor its maximum.

The condition also prevents invalid indexing during later operations.

### Step 2 — Extract the First Three Elements

```python
nums[:3]
```

Python slicing extracts a selected portion of a sequence.

The general syntax is:

```python
sequence[start:stop:step]
```

| Parameter | Meaning |
|---|---|
| `start` | Starting index, inclusive |
| `stop` | Ending index, exclusive |
| `step` | Interval between selected elements |

For the input:

```python
nums = [9, 3, 7, 1, 4, 2]
```

The expression:

```python
nums[:3]
```

returns:

```python
[9, 3, 7]
```

Only the elements at indices `0`, `1`, and `2` are selected.

### Step 3 — Sort the Three Elements

```python
nums = sorted(nums[:3])
```

The `sorted()` function returns a new list containing the selected elements in ascending order.

```text
Before sorting: [9, 3, 7]
After sorting:  [3, 7, 9]
```

Reassigning the local variable `nums` does not modify the original input list.

### Step 4 — Return the Middle Value

```python
return nums[1]
```

After sorting, index `1` contains the middle value of the three selected elements.

```text
Index:  0  1  2
Value:  3  7  9
           ↑
         Answer
```

The returned value is `7`.

---

## Understanding Python Slicing

An important distinction is the difference between the `stop` and `step` parameters.

### Extracting the First Three Elements

```python
nums = [9, 3, 7, 1, 4, 2]

print(nums[:3])
```

**Output:**

```python
[9, 3, 7]
```

### Extracting Every Third Element

```python
print(nums[::3])
```

**Output:**

```python
[9, 1]
```

These expressions perform different operations.

| Expression | Operation |
|---|---|
| `nums[:3]` | Select the first three elements |
| `nums[::3]` | Select every third element |
| `nums[1:3]` | Select elements at indices 1 and 2 |
| `nums[::-1]` | Reverse the entire sequence |

Correctly understanding slicing is important for avoiding unnecessary operations and incorrect array selections.

---

## Understanding `sort()` and `sorted()`

Python provides two common ways to sort lists.

| Feature | `sort()` | `sorted()` |
|---|---|---|
| Type | List method | Built-in function |
| Modifies the original list | Yes | No |
| Return value | `None` | New sorted list |
| Accepts an iterable as input | No positional iterable argument | Yes |

### Using `sort()`

```python
nums = [9, 3, 7]
nums.sort()

print(nums)
```

**Output:**

```python
[3, 7, 9]
```

### Using `sorted()`

```python
nums = [9, 3, 7, 1, 4, 2]
result = sorted(nums[:3])

print(result)
```

**Output:**

```python
[3, 7, 9]
```

An incorrect combination would be:

```python
nums.sort(nums[:3])
```

This raises a `TypeError` because the list's `sort()` method does not accept another list as a positional argument.

The `sorted()` function is appropriate here because the required operation is to sort a newly selected portion of the original array.

---

## Dry Run — Approach 2

**Input:**

```python
nums = [9, 3, 7, 1, 4, 2]
```

| Step | Operation | Result |
|---:|---|---|
| 1 | Check `len(nums) < 3` | False |
| 2 | Extract `nums[:3]` | `[9, 3, 7]` |
| 3 | Sort the extracted elements | `[3, 7, 9]` |
| 4 | Access index `1` | `7` |
| 5 | Return the answer | `7` |

### Final Output

```text
7
```

Notice that the elements `1`, `4`, and `2` are never examined.

This demonstrates why the solution does not depend on the original array length.

---

## Proof of Correctness

Assume the array contains at least three distinct elements.

Select any three elements and arrange them in ascending order:

```text
a < b < c
```

Since `a` is smaller than `b`, the element `b` cannot be the minimum of the entire array.

Since `c` is greater than `b`, the element `b` cannot be the maximum of the entire array.

Both conditions hold independently of the remaining elements.

Therefore, the middle value `b` is always a valid answer.

If the array contains fewer than three elements, every element must be either the minimum or maximum, so returning `-1` is correct.

Thus, the algorithm returns a valid result for every permitted input.

---

## Complexity Analysis — Approach 2

### Time Complexity — O(1)

| Operation | Time Complexity |
|---|---|
| Checking the array length | O(1) |
| Extracting three elements | O(1) |
| Sorting three elements | O(1) |
| Accessing the middle element | O(1) |

Although sorting normally requires O(n log n) time in the worst case, this solution always sorts exactly three elements.

```text
Sorting cost = O(3 log 3)
             = O(1)
```

The number of processed elements remains constant regardless of the input size.

**Final Time Complexity: O(1)**

### Auxiliary Space Complexity — O(1)

Python slicing creates a list containing at most three elements.

The sorting operation also processes only these three elements.

Neither operation requires memory proportional to the original input size.

**Final Auxiliary Space Complexity: O(1)**

---

## Edge Cases

### 1. Single Element

```python
nums = [7]
```

**Output:** `-1`

### 2. Two Elements

```python
nums = [8, 2]
```

**Output:** `-1`

### 3. Exactly Three Elements

```python
nums = [9, 3, 7]
```

**Output:** `7`

### 4. Already Sorted Array

```python
nums = [1, 2, 3, 4, 5]
```

**Optimized Output:** `2`

### 5. Reverse-Sorted Array

```python
nums = [5, 4, 3, 2, 1]
```

**Optimized Output:** `4`

### 6. Global Minimum and Maximum Outside the First Three Elements

```python
nums = [5, 2, 8, 1, 9, 4]
```

The first three elements become:

```python
[2, 5, 8]
```

**Optimized Output:** `5`

The actual global minimum is `1`, and the global maximum is `9`. Neither needs to be identified to guarantee that `5` is valid.

---

## Additional Test Cases

| Input | Original Approach | Optimized Approach |
|---|---:|---:|
| `[3,2,1,4]` | 2 | 2 |
| `[7]` | -1 | -1 |
| `[1,2]` | -1 | -1 |
| `[2,1,3]` | 2 | 2 |
| `[9,3,7,1,4,2]` | 2 | 7 |
| `[1,2,3,4,5]` | 4 | 2 |
| `[5,4,3,2,1]` | 2 | 4 |
| `[5,2,8,1,9,4]` | 4 | 5 |
| `[100,1,50]` | 50 | 50 |
| `[10,30,20,40]` | 20 | 20 |

Both approaches can produce different valid outputs because the problem accepts any element that is neither the minimum nor the maximum.

---

## Comparison of Approaches

| Feature | Full Array Sorting | Original Value Tracking | Optimized Three-Element Selection |
|---|---|---|---|
| Time Complexity | O(n log n) | O(n) | O(1) |
| Auxiliary Space | O(n) worst case in Python | O(1) | O(1) |
| Processes Entire Array | Yes | Yes | No |
| Finds Global Minimum and Maximum | Yes | Yes | No |
| Uses Sorting | Yes | No | Only three elements |
| Number of Elements Examined | n | 2n element visits | At most 3 |
| Preserves Original Input | Depends on implementation | Yes | Yes |

The original approach improves upon full-array sorting by using linear traversal and constant auxiliary space.

The optimized approach improves further by identifying a mathematical property that eliminates the need to process the entire array.

---

## Understanding Runtime vs. Time Complexity

The original linear-time implementation achieved a lower measured runtime percentile than some sorting-based solutions.

This illustrates the difference between asymptotic time complexity and actual execution time.

### Constant Factors

The original implementation performs two complete Python loops.

Although O(2n) simplifies to O(n), the additional operations still contribute to actual execution time.

### Built-in Function Optimization

Python's built-in sorting is implemented in optimized native code in CPython.

For small input sizes, built-in operations may execute faster than manually implemented Python loops, even when their theoretical worst-case complexity is higher.

### Small Input Constraints

The maximum input length for this problem is only 100.

At this scale, constant factors, interpreter overhead, and implementation details can significantly affect measured performance.

### Runtime Variability

LeetCode runtime measurements can fluctuate between submissions because of execution environment differences.

Therefore, a single runtime percentile should not be treated as a complete measure of algorithm quality.

Theoretical complexity describes how an algorithm scales as the input grows, while measured runtime describes its performance under particular execution conditions.

---

## LeetCode Submission Results

### Approach 1 — Maximum and Minimum Tracking

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 9558 / 9558 |
| Runtime | 28 ms |
| Runtime Beats | 5.92% |
| Memory Usage | 19.03 MB |
| Memory Beats | 80.35% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |

### Approach 2 — Constant-Time Optimization

| Metric | Result |
|---|---|
| Submission Status | Submission results not recorded |
| Time Complexity | O(1) |
| Auxiliary Space Complexity | O(1) |

The optimized approach is documented with its theoretical complexity and correctness analysis. Measured runtime and memory statistics will be added after submission.

---

## Key Learnings

### Python Fundamentals

- Understanding zero-based indexing.
- Safely initializing variables using the first element.
- Recognizing invalid array indices.
- Understanding Python slicing parameters.
- Differentiating between the `stop` and `step` parameters.
- Understanding the difference between `sort()` and `sorted()`.

### Array Problem Solving

- Tracking minimum and maximum values.
- Using conditional updates during traversal.
- Finding elements that satisfy multiple conditions.
- Handling single-element and two-element arrays.
- Returning immediately when a valid answer is sufficient.
- Preserving the original input array.

### Algorithmic Thinking

- Recognizing that finding global minimum and maximum values is not always necessary.
- Using input constraints to simplify algorithm design.
- Identifying mathematical properties that guarantee correctness.
- Distinguishing between middle position and middle value.
- Reducing the number of processed elements rather than only optimizing individual operations.
- Understanding why sorting a fixed number of elements takes constant time.

### Complexity Analysis

- Understanding consecutive versus nested loops.
- Simplifying O(2n) to O(n).
- Understanding constant-time and constant-space algorithms.
- Recognizing the difference between theoretical complexity and measured execution time.
- Understanding the effects of constant factors and implementation overhead.

---

## Related Problems

| Problem | Related Concept |
|---|---|
| #414 — Third Maximum Number | Extreme Value Tracking |
| #747 — Largest Number At Least Twice of Others | Maximum and Index Tracking |
| #1464 — Maximum Product of Two Elements in an Array | Maximum Element Selection |
| #1913 — Maximum Product Difference Between Two Pairs | Minimum and Maximum Selection |
| #2239 — Find Closest Number to Zero | Conditional Value Tracking |
| #2974 — Minimum Number Game | Sorting and Element Selection |

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Pattern:** Extreme Value Elimination and Constant-Size Selection  
**Supporting Concepts:** Sorting, Slicing, Conditional Statements, Mathematical Reasoning  
**Difficulty:** Easy

This problem demonstrates the progression from a direct linear-time solution to a constant-time algorithm by exploiting the properties of the input.

---

## Personal Reflection

My initial objective was to avoid sorting the entire array and achieve linear time complexity with constant auxiliary space.

I implemented two traversals: one to identify the minimum and maximum values and another to find an element different from both.

The solution passed all test cases, but its measured runtime percentile was lower than expected.

This led me to explore the difference between theoretical algorithmic efficiency and actual runtime performance.

The most important observation was that the problem does not require calculating the global minimum and maximum. It only requires proving that at least one element has a smaller and a greater element.

By selecting three distinct elements and returning their middle value, the problem can be solved without examining the rest of the array.

This optimization changed the way I approached the problem. Instead of asking how to process the entire array more efficiently, I learned to question whether processing the entire array was necessary.

The experience also reinforced the importance of Python indexing, slicing, built-in sorting functions, and edge-case handling.

---

## Conclusion

The original maximum and minimum tracking approach solves the problem in O(n) time and O(1) auxiliary space.

By recognizing that the middle value of any three distinct elements cannot be a global extreme, the optimized approach reduces the time complexity to O(1) while preserving constant auxiliary space.

### Final Complexity Comparison

| Approach | Time | Auxiliary Space |
|---|---|---|
| Full Array Sorting | O(n log n) | O(n) |
| Original Solution | O(n) | O(1) |
| Optimized Solution | O(1) | O(1) |

**The most effective optimization is sometimes not performing an operation faster, but recognizing that the operation is unnecessary.**