# LeetCode 125 — Valid Palindrome

**Difficulty:** Easy  
**Topics:** String, Two Pointers  
**Language:** Python 3  
**Problem Link:** https://leetcode.com/problems/valid-palindrome/

## Problem Description

Given a string `s`, determine whether it is a palindrome after converting all uppercase letters to lowercase and removing all non-alphanumeric characters.

Alphanumeric characters include letters and numbers.

A palindrome is a string that reads the same forward and backward.

Return `True` if the processed string is a palindrome; otherwise, return `False`.

### Example 1

**Input:**
```python
s = "A man, a plan, a canal: Panama"
```

**Output:**
```python
True
```

**Explanation:**

After removing non-alphanumeric characters and converting to lowercase:

```text
amanaplanacanalpanama
```

The cleaned string reads the same forward and backward.

### Example 2

**Input:**
```python
s = "race a car"
```

**Output:**
```python
False
```

**Explanation:**

The cleaned string is `raceacar`, which is not a palindrome.

### Example 3

**Input:**
```python
s = " "
```

**Output:**
```python
True
```

**Explanation:**

After removing non-alphanumeric characters, the string becomes empty. An empty string is considered a palindrome.

---

## My Problem-Solving Journey

### Step 1 — Developing My Own Approach

Before writing code, I independently identified the steps needed to solve the problem:

1. Remove spaces, punctuation, and other non-alphanumeric characters.
2. Convert the remaining characters to lowercase.
3. Reverse the cleaned string.
4. Compare the cleaned string with its reversed version.
5. Return `True` or `False` based on the comparison.

I chose to solve the problem using string manipulation rather than the two-pointer technique.

### Step 2 — Identifying Valid Characters

I recognized that Python provides the `.isalnum()` method to determine whether a character is a letter or a digit.

For example:

```python
print("a".isalnum())  # True
print("5".isalnum())  # True
print(" ".isalnum())  # False
print(",".isalnum())  # False
```

This allowed me to identify valid characters without manually checking every possible symbol.

### Step 3 — Understanding String Immutability

My initial implementation was:

```python
s = "A man, a plan, a canal: Panama"
p = ""

for i in s:
    if not i.isalnum():
        # I got stuck here
```

I realized that Python strings are immutable, so I could not directly remove individual characters from the original string.

With guidance, I learned to build a new string containing only the characters I wanted to keep.

### Step 4 — Correcting Python Syntax

I initially tried using:

```python
p.add(lowe(i))
```

However, strings do not have an `.add()` method, and `lowe()` is not a valid Python function.

I also tried:

```python
p + lower(i)
```

I learned two important concepts:

- Python uses `.lower()` to convert a string to lowercase.
- String concatenation must be assigned back to the variable if I want to retain the result.

The correct statement is:

```python
p = p + i.lower()
```

Or equivalently:

```python
p += i.lower()
```

### Step 5 — Completing My First Working Implementation

After correcting the syntax, I wrote:

```python
s = "Nook"
p = ""

for i in s:
    if i.isalnum():
        p = p + i.lower()

print(True if (p == p[::-1]) else False)
```

**Output:**

```python
False
```

The result is correct because `nook` is not a palindrome.

I then converted this implementation into the required LeetCode method.

---

## My Final Accepted Solution

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        p = ""

        for i in s:
            if i.isalnum():
                p += i.lower()

        return True if p == p[::-1] else False
```

**Submission Status: Accepted — 492 / 492 test cases passed**

---

## Explanation of My Solution

### Step 1 — Create an Empty String

```python
p = ""
```

The variable `p` stores the cleaned version of the original string.

### Step 2 — Traverse the Input String

```python
for i in s:
```

This loop visits each character in the input string.

### Step 3 — Check Whether the Character Is Alphanumeric

```python
if i.isalnum():
```

Only letters and digits are accepted.

Spaces, punctuation, and other non-alphanumeric characters are skipped.

### Step 4 — Convert to Lowercase and Append

```python
p += i.lower()
```

Each accepted character is converted to lowercase and added to the cleaned string.

### Step 5 — Compare With the Reversed String

```python
return True if p == p[::-1] else False
```

The expression `p[::-1]` creates a reversed copy of the cleaned string.

If the cleaned string and reversed string are equal, the function returns `True`.

Otherwise, it returns `False`.

---

## Dry Run

**Input:**

```python
s = "A man, a plan, a canal: Panama"
```

### Step 1 — Remove Invalid Characters and Convert to Lowercase

The algorithm processes each character, keeping only letters and digits.

| Original Character | Alphanumeric? | Action |
|---|---|---|
| `A` | Yes | Append `a` |
| Space | No | Skip |
| `m` | Yes | Append `m` |
| `a` | Yes | Append `a` |
| `n` | Yes | Append `n` |
| `,` | No | Skip |
| Space | No | Skip |
| `a` | Yes | Append `a` |
| Space | No | Skip |
| `p` | Yes | Append `p` |
| `l` | Yes | Append `l` |
| `a` | Yes | Append `a` |
| `n` | Yes | Append `n` |
| `,` | No | Skip |
| Space | No | Skip |
| `a` | Yes | Append `a` |
| Space | No | Skip |
| `c` | Yes | Append `c` |
| `a` | Yes | Append `a` |
| `n` | Yes | Append `n` |
| `a` | Yes | Append `a` |
| `l` | Yes | Append `l` |
| `:` | No | Skip |
| Space | No | Skip |
| `P` | Yes | Append `p` |
| `a` | Yes | Append `a` |
| `n` | Yes | Append `n` |
| `a` | Yes | Append `a` |
| `m` | Yes | Append `m` |
| `a` | Yes | Append `a` |

**Cleaned string:**

```python
p = "amanaplanacanalpanama"
```

### Step 2 — Reverse the Cleaned String

```python
p[::-1]
```

Result:

```python
"amanaplanacanalpanama"
```

### Step 3 — Compare Both Strings

```python
p == p[::-1]
```

Since both strings are identical:

```python
True
```

**Final Output:**

```python
True
```

---

## Complexity Analysis

Let `n` represent the length of the input string.

### Time Complexity — O(n) for the accepted problem constraints

The algorithm traverses the original string once to build the cleaned string.

It then reverses and compares the cleaned string, each requiring linear time.

In CPython, repeated string concatenation with `+=` can be optimized in common cases, although this is an implementation detail rather than a general guarantee.

For the accepted implementation, the expected practical time complexity is approximately:

**O(n)**

However, because Python strings are immutable, repeated concatenation is not guaranteed to be linear in every implementation. A conservative worst-case bound for this construction pattern is **O(n²)**.

### Auxiliary Space Complexity — O(n)

The cleaned string `p` requires up to O(n) memory.

The reversed string `p[::-1]` also requires up to O(n) memory.

Therefore:

**Auxiliary Space Complexity = O(n)**

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 492 / 492 |
| Runtime | 7 ms |
| Runtime Beats | 81.92% |
| Memory Usage | 19.35 MB |
| Memory Beats | 96.28% |
| Programming Language | Python 3 |
| Submission Date | November 30, 2026 |

*Runtime and memory measurements can vary between submissions and do not independently establish algorithmic complexity.*

---

## Comparison With Another Approach I Reviewed

After developing my solution, I reviewed another LeetCode solution that used multiple `.replace()` calls to remove individual punctuation characters.

### Repeated Replace Approach

```python
rs = s.replace(" ", "")
rs = rs.replace(",", "")
rs = rs.replace(":", "")

return rs.lower() == rs.lower()[::-1]
```

This is only an illustrative excerpt of that approach, not a complete solution for every possible punctuation character.

### Comparison

| Feature | My Solution | Repeated Replace Approach |
|---|---|---|
| Character filtering | `.isalnum()` | Multiple `.replace()` calls |
| Handles arbitrary non-alphanumeric characters | Yes | Only listed characters |
| Lowercase conversion | `.lower()` | `.lower()` |
| Palindrome check | Reversal and comparison | Reversal and comparison |
| Readability | Simple filtering loop | Longer manual replacement sequence |
| Auxiliary space | O(n) | O(n) |

I learned that a solution displaying a runtime of `0 ms` is not necessarily algorithmically superior.

Runtime measurements are affected by execution conditions and measurement precision.

A general solution that handles all valid inputs is more important than a single runtime result.

---

## What I Learned

1. How to identify alphanumeric characters using `.isalnum()`.
2. How to convert characters to lowercase using `.lower()`.
3. Why Python strings are immutable.
4. How to build a cleaned string using concatenation.
5. How to reverse a string using `[::-1]`.
6. How to compare a string with its reversed version.
7. How to return boolean values from a LeetCode function.
8. Why correctness and generality matter more than a single runtime measurement.
9. How to analyze time and space complexity.
10. Why solving a problem tagged with two pointers does not necessarily mean the implementation uses two pointers.

---

## Personal Reflection

I independently developed the overall algorithm before writing the implementation.

My first idea was to remove unwanted characters, convert the remaining characters to lowercase, reverse the cleaned string, and compare both versions.

During implementation, I struggled with Python string immutability and concatenation syntax.

With guidance, I corrected these issues and successfully implemented my original algorithm.

My final submission passed all 492 test cases.

Although the problem is commonly solved using two pointers, I used string construction and reversal. I still need more practice implementing two-pointer techniques independently.

**Solution Classification: Independent algorithm idea with guided Python syntax implementation.**

This problem strengthened my understanding of Python strings, character filtering, and palindrome checking.