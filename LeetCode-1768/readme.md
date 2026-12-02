# LeetCode 1768 — Merge Strings Alternately

**Difficulty:** Easy  
**Topics:** String, Two Pointers  
**Language:** Python 3  
**Problem Link:** https://leetcode.com/problems/merge-strings-alternately/

## Problem Description

Given two strings, `word1` and `word2`, merge them by adding characters in alternating order, starting with `word1`.

If one string is longer than the other, append the remaining characters to the end of the merged string.

### Example 1 — Equal Lengths

**Input:**
```python
word1 = "abc"
word2 = "pqr"
```

**Output:**
```text
"apbqcr"
```

### Example 2 — Second String Is Longer

**Input:**
```python
word1 = "ab"
word2 = "pqrs"
```

**Output:**
```text
"apbqrs"
```

### Example 3 — First String Is Longer

**Input:**
```python
word1 = "abcd"
word2 = "pq"
```

**Output:**
```text
"apbqcd"
```

---

## Approach — Index-Based String Merging

The solution uses a loop to visit character positions in both strings.

At each index:

1. Check whether `word1` has a character at that position.
2. If it does, append that character to the result.
3. Check whether `word2` has a character at the same position.
4. If it does, append that character.
5. Continue until both strings have been fully processed.

The loop runs up to the length of the longer string.

This approach handles strings of different lengths without accessing invalid indices.

## Python Solution

```python
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ans = ""
        n = max(len(word1), len(word2))

        for i in range(n):
            if i < len(word1):
                ans += word1[i]

            if i < len(word2):
                ans += word2[i]

        return ans
```

**Solution origin:** Provided during a guided learning session for streak maintenance.

This implementation has not been independently developed by me, and a LeetCode acceptance result has not yet been recorded in this README.

---

## Step-by-Step Explanation

### Step 1 — Initialize the Result

```python
ans = ""
```

Create an empty string to store the merged characters.

### Step 2 — Find the Longer String Length

```python
n = max(len(word1), len(word2))
```

Using the maximum length ensures that the loop continues until all characters from both strings have been considered.

### Step 3 — Traverse the Character Positions

```python
for i in range(n):
```

The loop visits each index from `0` to `n - 1`.

### Step 4 — Append a Character from word1

```python
if i < len(word1):
    ans += word1[i]
```

The condition checks whether the current index exists in `word1`.

If it does, append the corresponding character.

### Step 5 — Append a Character from word2

```python
if i < len(word2):
    ans += word2[i]
```

The same logic is applied to `word2`.

Since the check for `word1` comes first, the merged result always starts with a character from `word1` when one is available.

### Step 6 — Return the Merged String

```python
return ans
```

After all iterations, the result contains the characters in alternating order, followed by any remaining characters from the longer string.

---

## Dry Run

**Input:**

```python
word1 = "ab"
word2 = "pqrs"
```

Initial values:

```python
ans = ""
n = 4
```

| Iteration | Index | word1 Character | word2 Character | ans |
|---|---:|---|---|---|
| 1 | 0 | a | p | `"ap"` |
| 2 | 1 | b | q | `"apbq"` |
| 3 | 2 | None | r | `"apbqr"` |
| 4 | 3 | None | s | `"apbqrs"` |

**Final Output:**

```text
"apbqrs"
```

The length checks prevent indexing beyond the end of either string.

---

## Complexity Analysis

Let:

- `m` be the length of `word1`.
- `n` be the length of `word2`.

### Time Complexity

The loop runs `max(m, n)` times.

Each character is appended to the result once. However, repeated string concatenation using `+=` may copy the existing string, making the worst-case total cost quadratic.

**Worst-case Time Complexity: O((m + n)²)**

### Space Complexity

The resulting string contains `m + n` characters.

**Space Complexity: O(m + n)**

---

## Possible Optimization — List and Join

An alternative is to collect characters in a list and join them once at the end.

```python
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        ans = []
        n = max(len(word1), len(word2))

        for i in range(n):
            if i < len(word1):
                ans.append(word1[i])

            if i < len(word2):
                ans.append(word2[i])

        return "".join(ans)
```

**Time Complexity: O(m + n)**  
**Space Complexity: O(m + n)**

This avoids repeated string concatenation and provides a linear-time construction method.

The optimized version is included for future study, not as an independently developed or submitted solution.

---

## Concepts to Learn

This problem provides practice with:

1. Traversing two strings using a shared index.
2. Constructing an output from multiple inputs.
3. Using conditions to avoid invalid indexing.
4. Handling inputs of unequal lengths.
5. Understanding why `max()` is useful when processing two sequences.
6. Comparing string concatenation with list-based construction.
7. Analyzing time and space complexity.

---

