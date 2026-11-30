# LeetCode 344 — Reverse String

**Difficulty:** Easy  
**Topics:** Two Pointers, String, Array  
**Language:** Python 3  
**Problem Link:** https://leetcode.com/problems/reverse-string/

## Problem Description

Given an array of characters `s`, reverse the array in-place.

The function must modify the original array without returning anything.

**Constraint:** Use O(1) extra memory.

### Example 1

**Input:**
```python
s = ["h", "e", "l", "l", "o"]
```

**Output:**
```python
["o", "l", "l", "e", "h"]
```

### Example 2

**Input:**
```python
s = ["H", "a", "n", "n", "a", "h"]
```

**Output:**
```python
["h", "a", "n", "n", "a", "H"]
```

---

## My Problem-Solving Journey

### Attempt 1 — Python Slicing

My first idea was to reverse the array using Python slicing.

```python
s = ["h", "e", "l", "l", "o"]

s[:] = s[::-1]

print(s)
```

**Output:**
```python
["o", "l", "l", "e", "h"]
```

This produced the correct output and modified the original list through slice assignment.

However, I learned that `s[::-1]` creates a new reversed list, requiring O(n) extra space.

Therefore, although this approach produces the correct result, it does not satisfy the problem's O(1) auxiliary-space requirement.

### Attempt 2 — Swapping Elements In-Place

After understanding the space constraint, I developed another approach independently.

My idea was:

1. Start from the first and last positions of the array.
2. Swap the characters at those positions.
3. Move the positions toward the middle.
4. Repeat until half the array has been processed.

I implemented this using a `for` loop and a pointer `p` starting at the final index.

**My original code:**

```python
s = ["H", "a", "n", "n", "a", "h"]

p = len(s) - 1

for i in range(len(s) // 2):
    s[i], s[p] = s[p], s[i]
    p -= 1

print(s)
```

**Output:**
```python
["h", "a", "n", "n", "a", "H"]
```

This approach successfully reverses the array without creating another list.

I then adapted the same logic into the required LeetCode method and submitted it successfully.

---

## My Final Accepted Solution

```python
class Solution:
    def reverseString(self, s: list[str]) -> None:
        p = len(s) - 1

        for i in range(len(s) // 2):
            s[i], s[p] = s[p], s[i]
            p -= 1
```

## Explanation

### Step 1 — Initialize the Right Pointer

```python
p = len(s) - 1
```

The variable `p` points to the final element of the array.

For an array of length 6:

```python
p = 5
```

### Step 2 — Traverse Half the Array

```python
for i in range(len(s) // 2):
```

The loop variable `i` moves from left to right.

We only need to process half the array because each swap places two characters in their reversed positions.

### Step 3 — Swap the Characters

```python
s[i], s[p] = s[p], s[i]
```

Python's multiple assignment allows two elements to be swapped without manually declaring a temporary variable.

### Step 4 — Move the Right Pointer

```python
p -= 1
```

After every swap, the right pointer moves one position toward the beginning.

The left pointer `i` advances automatically through the `for` loop.

When the pointers reach the middle, the reversal is complete.

---

## Dry Run

**Input:**

```python
s = ["H", "a", "n", "n", "a", "h"]
```

Array length = 6

Initial right pointer:

```python
p = 5
```

Number of iterations:

```python
len(s) // 2 = 3
```

| Iteration | i | p | Elements Swapped | Array After Swap |
|---|---|---|---|---|
| Initial | — | 5 | — | `["H","a","n","n","a","h"]` |
| 1 | 0 | 5 | H ↔ h | `["h","a","n","n","a","H"]` |
| 2 | 1 | 4 | a ↔ a | `["h","a","n","n","a","H"]` |
| 3 | 2 | 3 | n ↔ n | `["h","a","n","n","a","H"]` |

**Final output:**

```python
["h", "a", "n", "n", "a", "H"]
```

The same algorithm also works for odd-length arrays. The middle character stays in its original position.

---

## Complexity Analysis

### Time Complexity: O(n)

The loop executes `n // 2` times, where `n` is the number of characters.

Each iteration performs a constant-time swap.

Therefore:

**Time Complexity = O(n)**

### Auxiliary Space Complexity: O(1)

The solution uses only the pointer `p` and the loop variable `i`.

No additional array is created.

**Auxiliary Space Complexity = O(1)**

---

## Comparison of My Approaches

| Approach | Time Complexity | Auxiliary Space | Meets Constraints |
|---|---|---|---|
| Slicing (`s[::-1]`) | O(n) | O(n) | No |
| Two-pointer swapping | O(n) | O(1) | Yes |

Both approaches reverse the array correctly, but the second approach satisfies the required space constraint.

---

## LeetCode Submission Results

**Status: Accepted**

| Metric | Result |
|---|---|
| Test Cases Passed | 477 / 477 |
| Runtime | 2 ms |
| Runtime Beats | 62.59% |
| Memory Usage | 23.52 MB |
| Memory Beats | 20.29% |
| Language | Python 3 |
| Submission Date | November 30, 2026 |

*Runtime and memory percentiles reflect this particular LeetCode submission and may vary between runs.*

---

## What I Learned

1. How to reverse an array in-place.
2. How Python slicing can create an additional list.
3. Why producing the correct output is not always enough to satisfy a problem's constraints.
4. How to swap two elements using Python multiple assignment.
5. How to use two pointers moving toward the center.
6. Why reversing an array requires only half as many swaps as the number of elements.
7. How to achieve O(n) time complexity with O(1) auxiliary space.

## Personal Reflection

I initially solved the problem using Python slicing, which produced the correct reversed array.

After learning that slicing requires O(n) extra space, I independently developed a swapping approach using two positions.

I used a `for` loop for the left position and a separate variable for the right position.

My solution passed all 477 test cases without requiring algorithmic hints for the swapping technique.

This problem helped me gain confidence in implementing two-pointer logic independently.

I still need more practice recognizing and applying two-pointer patterns in unfamiliar problems.

**Solution Classification: Independently solved — with the space constraint clarified before developing the final approach.**