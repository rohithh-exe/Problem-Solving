# 485. Max Consecutive Ones

**Difficulty:** Easy  
**Topic:** Array  
**Language:** Python  
**Status:** Accepted  
**Problem:** https://leetcode.com/problems/max-consecutive-ones/

---

## Problem Description

Given a binary array `nums`, return the maximum number of consecutive `1`s in the array.

### Example 1

**Input:**
```python
nums = [1, 1, 0, 1, 1, 1]
```

**Output:**
```python
3
```

**Explanation:** The longest consecutive sequence of `1`s contains three elements.

### Example 2

**Input:**
```python
nums = [1, 0, 1, 1, 0, 1]
```

**Output:**
```python
2
```

---

## My Initial Approach

Before writing code, I came up with two possible approaches.

**Approach 1 — Splitting the Array**

My first idea was to split the array wherever a `0` occurred and find the maximum length among the resulting groups.

I later learned that Python lists do not directly support the `.split()` method.

I also discovered that a similar approach can be implemented using Python's `bytes` type, although it requires additional memory.

**Approach 2 — Loop and Counter**

My second idea was to traverse the array using a loop and maintain a counter for consecutive `1`s.

I chose this approach because it allows the problem to be solved in one traversal using constant auxiliary space.

---

## Algorithm

1. Initialize `maximum = 0` to store the longest sequence found.
2. Initialize `count = 0` to track the current consecutive sequence.
3. Traverse the array from left to right.
4. If the current element is `1`:
   - Increment `count`.
   - Update `maximum` if `count` exceeds it.
5. Otherwise, reset `count` to `0`.
6. Return `maximum`.

---

## My Accepted Python Solution

```python
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        maximum = 0
        count = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
                if count > maximum:
                    maximum = count
            else:
                count = 0

        return maximum
```

---

## Step-by-Step Dry Run

**Input:**

```python
nums = [1, 1, 0, 1, 1, 1]
```

Initially:

```python
maximum = 0
count = 0
```

| Index | Element | Action | count | maximum |
|---|---|---|---|---|
| 0 | 1 | Increase count | 1 | 1 |
| 1 | 1 | Increase count | 2 | 2 |
| 2 | 0 | Reset count | 0 | 2 |
| 3 | 1 | Increase count | 1 | 2 |
| 4 | 1 | Increase count | 2 | 2 |
| 5 | 1 | Increase count | 3 | 3 |

**Final Output:**

```python
3
```

---

## Mistakes and Debugging

During my initial implementation, I made a few logical mistakes.

### Mistake 1 — Increasing Maximum Directly

I initially wrote:

```python
maximum += 1
```

This was incorrect because `maximum` should represent the longest sequence found so far, not the number of `1`s encountered.

I corrected the logic by comparing the current count against the maximum.

### Mistake 2 — Incorrect Else Placement

My initial `else` belonged to the condition:

```python
if count > maximum:
```

This caused the counter to reset whenever the current sequence failed to exceed the previous maximum.

I learned that the counter should reset **only when the current array element is `0`**.

### Mistake 3 — Separating Current Count from Maximum Count

I initially struggled with updating both variables correctly.

I learned that:

- `count` tracks the current consecutive sequence.
- `maximum` remembers the longest sequence encountered.
- Resetting `count` must not reset `maximum`.

After correcting these mistakes, my solution passed all test cases.

---

## Complexity Analysis

### Time Complexity — O(n)

The algorithm traverses the array exactly once.

Each iteration performs constant-time comparisons and assignments.

Therefore:

**Time Complexity: O(n)**

### Auxiliary Space Complexity — O(1)

The algorithm uses only two additional variables:

```python
maximum
count
```

No additional arrays or data structures are created.

Therefore:

**Auxiliary Space Complexity: O(1)**

---

## Alternative Approach — Bytes and Split

After solving the problem, I examined another solution that closely matched my original splitting idea.

```python
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        return len(max(bytes(nums).split(b'\x00')))
```

This solution converts the binary array into bytes, splits it at zero bytes, and finds the longest resulting sequence.

Because the nonzero bytes are all `\x01`, Python's lexicographic comparison selects a longest sequence.

### Complexity Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Loop and Counter | O(n) | O(1) |
| Bytes and Split | O(n) | O(n) |

Although the alternative solution showed a lower reported runtime, my loop approach requires less auxiliary memory.

LeetCode runtime measurements can vary between submissions.

---

## Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases | 45 / 45 |
| Runtime | 10 ms |
| Runtime Beats | 90.02% |
| Memory | 21.95 MB |
| Memory Beats | 14.91% |
| Submission Date | November 29, 2026 |

---

## What I Learned

- How to track consecutive elements using a counter.
- How to maintain a running maximum.
- Why a counter must reset when a sequence is interrupted.
- How incorrect `if` and `else` placement affects program logic.
- How to solve an array problem in O(n) time and O(1) auxiliary space.
- Why shorter code or lower reported runtime does not always mean better algorithmic efficiency.
- How my initial splitting idea could be implemented using a different Python data type.

## Key Takeaway

This problem strengthened my understanding of array traversal, conditional statements, counters, and maintaining state across iterations.

I developed two initial ideas, chose the loop-based approach, debugged mistakes in my implementation, and successfully submitted an O(n) solution.

The most important lesson was understanding the difference between **tracking the current sequence and remembering the longest sequence found so far**.