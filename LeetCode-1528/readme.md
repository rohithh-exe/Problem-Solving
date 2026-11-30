# LeetCode 1528 — Shuffle String

**Difficulty:** Easy  
**Topics:** Array, String  
**Language:** Python 3  
**Problem:** [1528. Shuffle String](https://leetcode.com/problems/shuffle-string/)  
**Status:** Accepted

---

## Problem Description

You are given a string `s` and an integer array `indices` of the same length.

The string must be rearranged so that the character originally at position `i` moves to position `indices[i]`.

Return the rearranged string.

### Example 1

**Input:**

```python
s = "codeleet"
indices = [4, 5, 6, 7, 0, 2, 1, 3]
```

**Output:**

```text
"leetcode"
```

### Example 2

**Input:**

```python
s = "abc"
indices = [0, 1, 2]
```

**Output:**

```text
"abc"
```

### Important Observation

The problem requires moving characters to their designated positions.

For example:

```python
s[0] = "c"
indices[0] = 4
```

This means the character `"c"` must be placed at index `4` in the resulting string.

The key relationship is:

```python
result[indices[i]] = s[i]
```

---

## My Problem-Solving Journey

### Attempt 1 — Reading Characters Using Indices

My first idea was to traverse the `indices` array and append the corresponding characters to a new string.

**My original code:**

```python
s = "codeleet"
q = ""
indices = [4, 5, 6, 7, 0, 2, 1, 3]

for i in range(len(indices)):
    q += s[indices[i]]

print(q)
```

**My output:**

```text
leetcdoe
```

**Expected output:**

```text
leetcode
```

### Why This Attempt Failed

I incorrectly interpreted `indices[i]` as the position from which a character should be read.

My statement:

```python
q += s[indices[i]]
```

retrieved characters from the positions specified by `indices`.

However, the problem required placing each original character at its corresponding destination index.

The correct relationship is:

```python
q[indices[i]] = s[i]
```

I also needed a mutable structure because Python strings do not support direct character assignment.

---

### Attempt 2 — Using a List for Index Assignment

After understanding that I needed to place characters at specific positions, I converted the string into a list.

**My second attempt:**

```python
s = "codeleet"
q = list(s)
indices = [4, 5, 6, 7, 0, 2, 1, 3]

for i in indices:
    q[indices[i]] = s[i]

print("".join(q))
```

This was closer to the correct solution because I used indexed assignment.

However, there was another mistake in my loop.

### Mistake: Iterating Over Values Instead of Positions

I wrote:

```python
for i in indices:
```

This makes `i` take the actual values stored in `indices`:

```text
4, 5, 6, 7, 0, 2, 1, 3
```

But I needed `i` to represent the original character positions:

```text
0, 1, 2, 3, 4, 5, 6, 7
```

A failing test case was:

```python
s = "abc"
indices = [2, 0, 1]
```

**My output:**

```text
cab
```

**Expected output:**

```text
bca
```

The fix was to iterate over positions rather than values:

```python
for i in range(len(indices)):
```

This ensured that `s[i]` referred to the correct original character.

---

### Attempt 3 — Corrected Solution

I corrected the loop and retained my indexed assignment.

```python
s = "codeleet"
q = list(s)
indices = [4, 5, 6, 7, 0, 2, 1, 3]

for i in range(len(indices)):
    q[indices[i]] = s[i]

print("".join(q))
```

**Output:**

```text
leetcode
```

This produced the expected result.

I then submitted the same approach on LeetCode.

---

## Final Accepted Solution

```python
class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        q = list(s)

        for i in range(len(indices)):
            q[indices[i]] = s[i]

        return "".join(q)
```

**Submission Result: Accepted — 399 / 399 test cases passed**

---

## Step-by-Step Explanation

### Step 1 — Convert the String Into a List

```python
q = list(s)
```

Python strings are immutable, meaning individual characters cannot be changed through indexed assignment.

For example, this is invalid:

```python
s[0] = "a"
```

By converting the string into a list, I can modify elements using their indices.

For the input:

```python
s = "codeleet"
```

The initial list is:

```python
q = ["c", "o", "d", "e", "l", "e", "e", "t"]
```

Every position will eventually be overwritten because `indices` contains each destination position exactly once.

### Step 2 — Traverse the Original Character Positions

```python
for i in range(len(indices)):
```

This iterates through all valid original indices, from `0` to `len(indices) - 1`.

### Step 3 — Place Each Character at Its Destination

```python
q[indices[i]] = s[i]
```

Here:

- `s[i]` is the character from the original string.
- `indices[i]` is the destination position.
- `q[indices[i]]` is where that character is placed.

The original string `s` is used to read characters, so rearranging `q` does not interfere with later reads.

### Step 4 — Convert the List Back Into a String

```python
return "".join(q)
```

The `join()` method combines the characters into the final string without adding separators.

---

## Detailed Dry Run

**Input:**

```python
s = "codeleet"
indices = [4, 5, 6, 7, 0, 2, 1, 3]
```

Initially:

```python
q = ["c", "o", "d", "e", "l", "e", "e", "t"]
```

| `i` | `s[i]` | `indices[i]` | Assignment |
|---|---|---|---|
| 0 | c | 4 | `q[4] = "c"` |
| 1 | o | 5 | `q[5] = "o"` |
| 2 | d | 6 | `q[6] = "d"` |
| 3 | e | 7 | `q[7] = "e"` |
| 4 | l | 0 | `q[0] = "l"` |
| 5 | e | 2 | `q[2] = "e"` |
| 6 | e | 1 | `q[1] = "e"` |
| 7 | t | 3 | `q[3] = "t"` |

After all iterations:

```python
q = ["l", "e", "e", "t", "c", "o", "d", "e"]
```

Joining the characters:

```python
"".join(q)
```

**Final output:**

```text
leetcode
```

---

## Complexity Analysis

Let `n` be the length of the input string.

### Time Complexity — O(n)

The solution performs three main operations:

1. `list(s)` converts the string into a list, taking O(n) time.
2. The loop visits each character once, taking O(n) time.
3. `"".join(q)` combines all characters, taking O(n) time.

Therefore:

\[
T(n) = O(n) + O(n) + O(n)
\]

Ignoring constant factors:

\[
\boxed{O(n)}
\]

### Auxiliary Space Complexity — O(n)

The list `q` contains `n` characters.

The returned string also requires space proportional to the input length.

Therefore:

\[
\boxed{O(n)}
\]

---

## Comparison With Another Accepted Solution

After submitting my solution, I compared it with another implementation that LeetCode displayed as having a runtime of 0 ms.

### My Solution

```python
class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        q = list(s)

        for i in range(len(indices)):
            q[indices[i]] = s[i]

        return "".join(q)
```

### Other Solution

```python
class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        ans = []
        fin = [""] * len(s)

        for ch in s:
            ans.append(ch)

        for i in range(len(indices)):
            fin[indices[i]] = ans[i]

        return "".join(fin)
```

### Comparison

| Feature | My Solution | Other Solution |
|---|---|---|
| Explicit loops | 1 | 2 |
| Intermediate lists | 1 | 2 |
| Character copying | `list(s)` | `append()` loop |
| Time complexity | O(n) | O(n) |
| Auxiliary space | O(n) | O(n) |
| Displayed runtime | 1 ms | 0 ms |

### Why Can Two Loops Still Be O(n)?

The other solution uses two consecutive loops, each processing `n` elements.

Therefore:

\[
O(n) + O(n) = O(2n) = O(n)
\]

Both solutions have the same asymptotic time complexity.

However, the number of explicit loops alone does not determine the actual execution speed.

Python's `list(s)` is an efficient built-in operation, while manually appending each character involves Python-level iteration.

LeetCode's displayed runtime can also fluctuate because of measurement precision and execution conditions.

A reported runtime of 0 ms does not mean that the algorithm takes literally zero time.

### My Conclusion

My implementation is shorter and uses fewer intermediate lists.

The other implementation is not inherently better simply because its displayed runtime is lower.

For this problem, I prefer my solution because it is easier to read and achieves the same O(n) time and O(n) auxiliary-space complexity.

---

## Possible Improvement

Instead of copying the original characters into the result list:

```python
q = list(s)
```

I could initialize a list containing empty strings:

```python
q = [""] * len(s)
```

Then assign each character to its destination.

```python
class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        q = [""] * len(s)

        for i in range(len(indices)):
            q[indices[i]] = s[i]

        return "".join(q)
```

This approach avoids copying the original characters into positions that will be overwritten.

Both implementations remain O(n) in time and auxiliary space.

**Note:** This is an optional improvement discussed after my accepted submission, not the code I originally submitted.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 399 / 399 |
| Runtime | 1 ms |
| Runtime Beats | 45.57% |
| Memory Usage | 19.28 MB |
| Memory Beats | 37.99% |
| Language | Python 3 |
| Submission Date | December 1, 2026 |

---

## What I Learned

1. How to rearrange characters using a permutation array.
2. The difference between reading from an index and writing to an index.
3. Why Python strings cannot be modified directly.
4. How to convert a string into a mutable list using `list()`.
5. How indexed assignment works in Python lists.
6. The difference between `for i in indices` and `for i in range(len(indices))`.
7. How to rebuild a string using `"".join()`.
8. Why consecutive loops can still have O(n) time complexity.
9. Why a lower displayed runtime does not automatically mean a better algorithm.
10. How to compare solutions based on readability, memory usage, and complexity rather than runtime alone.

---

## Personal Reflection

This was my 30th accepted LeetCode problem.

My first approach was incorrect because I used the permutation array to read characters rather than determine their destination positions.

After receiving guidance about indexed assignment, I converted the string into a list and attempted to place each character at its correct index.

I then made another mistake by iterating over the values in `indices` instead of the original character positions.

After identifying that issue, I corrected the loop myself and successfully implemented the rearrangement.

My final submission passed all 399 test cases.

I also compared my solution against another accepted implementation that used two loops and displayed a runtime of 0 ms.

That comparison helped me understand that a solution should not be judged only by its displayed execution time.

I received guidance on the meaning of destination indices, mutable lists, and index-based iteration. I then corrected and submitted my own code.

---
