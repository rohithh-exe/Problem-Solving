# LeetCode 1108 — Defanging an IP Address

**Difficulty:** Easy  
**Topics:** String  
**Language:** Python 3  
**Problem Link:** https://leetcode.com/problems/defanging-an-ip-address/

## Problem Description

Given a valid IPv4 address as a string, return a defanged version of that address.

To defang the IP address, replace every period (`.`) with `[.]`.

All other characters must remain unchanged.

### Example 1

**Input:**
```python
address = "1.1.1.1"
```

**Output:**
```text
"1[.]1[.]1[.]1"
```

### Example 2

**Input:**
```python
address = "255.100.50.0"
```

**Output:**
```text
"255[.]100[.]50[.]0"
```

---

## My Approach — Character Traversal and Replacement

I independently solved this problem using a list, a loop, and conditional statements.

My logic was:

1. Convert the input string into a list of characters.
2. Create an empty list to store the result.
3. Traverse the characters using their indices.
4. Check whether the current character is a period (`.`).
5. If it is a period, append `[.]` to the result.
6. Otherwise, append the original character.
7. Join the result into a string and return it.

This approach preserves the original order of all characters while replacing only the periods.

## My Accepted Python Solution

```python
class Solution:
    def defangIPaddr(self, address: str) -> str:
        l = list(address)
        q = []

        for i in range(len(l)):
            if l[i] == '.':
                q.append("[.]")
            else:
                q.append(l[i])

        return "".join(q)
```

**Status: Accepted — 62 / 62 test cases passed**

This was my original independently written solution. No algorithmic hints were required.

---

## Step-by-Step Explanation

### Step 1 — Convert the String into a List

```python
l = list(address)
```

For:

```python
address = "1.1.1.1"
```

The resulting list is:

```python
['1', '.', '1', '.', '1', '.', '1']
```

This allows each character to be accessed by its index.

### Step 2 — Initialize the Result List

```python
q = []
```

The list `q` will store the characters and replacement strings in their correct order.

### Step 3 — Traverse the Characters

```python
for i in range(len(l)):
```

The loop visits every character from index `0` to `len(l) - 1`.

### Step 4 — Replace Periods

```python
if l[i] == '.':
    q.append("[.]")
```

When the current character is a period, append `[.]` instead of the original period.

### Step 5 — Preserve Other Characters

```python
else:
    q.append(l[i])
```

When the character is not a period, append it without modification.

### Step 6 — Construct the Final String

```python
return "".join(q)
```

The `join()` method combines the stored elements into one string.

The empty separator `""` ensures that no additional characters are inserted between elements.

---

## Dry Run

**Input:**

```python
address = "1.1.1.1"
```

Initial values:

```python
l = ['1', '.', '1', '.', '1', '.', '1']
q = []
```

| Iteration | Index | Character | Action | Result List |
|---|---:|---|---|---|
| 1 | 0 | `'1'` | Append original | `['1']` |
| 2 | 1 | `'.'` | Append `[.]` | `['1', '[.]']` |
| 3 | 2 | `'1'` | Append original | `['1', '[.]', '1']` |
| 4 | 3 | `'.'` | Append `[.]` | `['1', '[.]', '1', '[.]']` |
| 5 | 4 | `'1'` | Append original | `['1', '[.]', '1', '[.]', '1']` |
| 6 | 5 | `'.'` | Append `[.]` | `['1', '[.]', '1', '[.]', '1', '[.]']` |
| 7 | 6 | `'1'` | Append original | `['1', '[.]', '1', '[.]', '1', '[.]', '1']` |

Finally:

```python
"".join(q)
```

**Output:**

```text
"1[.]1[.]1[.]1"
```

---

## Complexity Analysis

Let `n` be the number of characters in the input string.

### Time Complexity — O(n)

The algorithm performs three main operations:

1. `list(address)` copies the `n` input characters into a list — O(n).
2. The loop visits each character once — O(n).
3. `"".join(q)` constructs the final string — O(n).

The total work is:

\[
O(n) + O(n) + O(n) = O(n)
\]

**Final Time Complexity: O(n)**

### Auxiliary Space Complexity — O(n)

The implementation creates:

- `l`, containing the original characters — O(n).
- `q`, containing the output pieces — O(n).
- The final string returned by `join()` — O(n).

Therefore:

**Final Auxiliary Space Complexity: O(n)**

The algorithm uses additional memory proportional to the input length.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 62 / 62 |
| Runtime | 47 ms |
| Runtime Beats | 44.88% |
| Memory Usage | 19.06 MB |
| Memory Beats | 77.40% |
| Language | Python 3 |
| Submission Date | December 1, 2026 |

The submission passed all available test cases.

Runtime percentile comparisons can vary between submissions and execution environments. The important result is that the algorithm is correct and has linear time complexity.

---

## Possible Improvement

My original solution converts the string into a list before iterating over it.

However, Python strings are directly iterable, so the intermediate list can be avoided.

An alternative implementation is:

```python
class Solution:
    def defangIPaddr(self, address: str) -> str:
        q = []

        for ch in address:
            if ch == ".":
                q.append("[.]")
            else:
                q.append(ch)

        return "".join(q)
```

This avoids the extra character list while preserving the same O(n) time and O(n) auxiliary-space complexity.

Python also provides a built-in replacement method:

```python
class Solution:
    def defangIPaddr(self, address: str) -> str:
        return address.replace(".", "[.]")
```

This is a concise alternative, but my original loop-based implementation demonstrates the underlying character-processing logic.

**Note:** These alternatives are learning references, not the code used for my recorded accepted submission.

---

## What I Learned

1. How to convert a string into a list of characters.
2. How to traverse characters using a loop and indexing.
3. How to identify a specific character using a conditional statement.
4. How to preserve characters that do not need modification.
5. How to construct a new string using a list and `join()`.
6. How to distinguish between modifying an existing object and constructing a new result.
7. How to analyze the time and auxiliary-space complexity of string-processing algorithms.
8. How to recognize unnecessary intermediate data structures without changing the correctness of an algorithm.

---

## Personal Reflection

This was an independently solved string-manipulation problem.

I understood that the task required replacing only the periods while preserving every other character.

I chose to convert the string into a list, traverse it using indices, and append either the replacement string or the original character to a result list.

My initial implementation was correct and passed all 62 test cases without requiring hints or algorithmic assistance.

After completing the problem, I reviewed how directly iterating over the input string could eliminate an unnecessary intermediate list.

This exercise strengthened my understanding of conditional character replacement and string reconstruction.

**Solution Classification: Independently Solved**

- Algorithm design: Independent
- Python implementation: Independent
- Debugging assistance: None required
- Submission: Accepted
- Post-solution optimization discussion: Assisted

The main takeaway is that I can independently translate a straightforward string-processing requirement into a correct Python implementation.