# LeetCode 557 — Reverse Words in a String III

**Difficulty:** Easy  
**Topics:** String, Two Pointers  
**Language:** Python 3  
**Problem Link:** https://leetcode.com/problems/reverse-words-in-a-string-iii/

## Problem Description

Given a string `s`, reverse the characters of each word while preserving the original order of the words and the spaces between them.

### Example 1

**Input:**
```python
s = "Let's take LeetCode contest"
```

**Output:**
```python
"s'teL ekat edoCteeL tsetnoc"
```

### Example 2

**Input:**
```python
s = "Mr Ding"
```

**Output:**
```python
"rM gniD"
```

---

## My Problem-Solving Journey

### Attempt 1 — Reversing the Entire String

My initial approach was:

```python
s = "Let's take LeetCode contest"
p = s[::-1]
print(p)
```

**Output:**
```text
tsetnoc edoCteeL ekat s'teL
```

This reversed the entire sentence, including the order of the words.

However, the problem requires reversing each word individually while keeping the original word order.

**What I learned:** Reversing an entire string is different from reversing each word inside a string.

### Attempt 2 — Splitting the Sentence

I identified Python's `.split()` method as a way to separate the sentence into individual words.

```python
s = "Let's take LeetCode contest"
p = s.split(" ")
```

Result:

```python
["Let's", "take", "LeetCode", "contest"]
```

I then tried to apply the swapping technique I had previously used in LeetCode #344.

My initial code was:

```python
s = "Let's take LeetCode contest"
p = s.split(" ")

print(p)

for i in range(len(p)):
    q = len(p[i]) - 1

    for j in range(i // 2):
        p[j], p[q] = p[q], p[j]

    print(p)
```

This implementation had two main issues:

1. `i` represented the index of the current word, not its length.
2. `p[j]` and `p[q]` accessed entire words instead of individual characters.

I learned that the inner loop needed to depend on the length of the current word.

### Attempt 3 — Converting Words into Character Lists

Since Python strings are immutable, I learned to convert each word into a list of characters.

```python
chars = list(p[i])
```

I then used swapping:

```python
chars[j], chars[q] = chars[q], chars[j]
```

And moved the right pointer backward:

```python
q -= 1
```

After reversing the characters, I learned to convert the list back into a string using:

```python
"".join(chars)
```

To combine the words into a sentence, I used:

```python
" ".join(p)
```

I initially struggled with the placement of these operations inside nested loops.

### Attempt 4 — Incorrect Loop Placement

One of my later attempts was:

```python
s = "Let's take LeetCode contest"
p = s.split(" ")

print(p)

for i in range(len(p)):
    q = len(p[i]) - 1

    for j in range(len(p[i]) // 2):
        chars = list(p[i])
        chars[j], chars[q] = chars[q], chars[j]
        q -= 1
        p[i] = "".join(chars)

w = "".join(p)
print(w)
```

The main mistakes were:

- Creating `chars` inside the inner loop, which recreated the character list during each iteration.
- Updating `p[i]` before all the swaps were complete.
- Joining the words using `""` instead of `" "`, removing the spaces between them.

After struggling with these issues, I requested the complete solution.

---

## My Final Accepted Solution — Guided Swapping Approach

```python
class Solution:
    def reverseWords(self, s: str) -> str:
        p = s.split(" ")

        for i in range(len(p)):
            chars = list(p[i])
            q = len(chars) - 1

            for j in range(len(chars) // 2):
                chars[j], chars[q] = chars[q], chars[j]
                q -= 1

            p[i] = "".join(chars)

        return " ".join(p)
```

**Submission Status: Accepted — 29 / 29 test cases passed**

This implementation was provided to me after I requested help. I studied it and submitted it successfully.

---

## Explanation of the Accepted Solution

### Step 1 — Split the Sentence

```python
p = s.split(" ")
```

This separates the sentence into individual words.

For example:

```python
["Let's", "take", "LeetCode", "contest"]
```

### Step 2 — Process Each Word

```python
for i in range(len(p)):
```

The outer loop visits each word.

### Step 3 — Convert the Current Word into a List

```python
chars = list(p[i])
```

Strings cannot be modified directly by assigning to individual character positions.

Converting the word into a list allows character swapping.

### Step 4 — Initialize the Right Pointer

```python
q = len(chars) - 1
```

The right pointer starts at the final character of the current word.

### Step 5 — Reverse the Characters

```python
for j in range(len(chars) // 2):
    chars[j], chars[q] = chars[q], chars[j]
    q -= 1
```

The left position `j` moves forward through the loop.

The right position `q` moves backward after each swap.

Only half the characters need to be processed.

### Step 6 — Update the Word

```python
p[i] = "".join(chars)
```

After all swaps for the current word are complete, the character list is converted back into a string.

### Step 7 — Join the Reversed Words

```python
return " ".join(p)
```

The words are combined using spaces, preserving their original order.

---

## Dry Run

**Input:**

```python
s = "Hello World"
```

### Step 1 — Split

```python
p = ["Hello", "World"]
```

### Step 2 — Reverse "Hello"

```python
chars = ["H", "e", "l", "l", "o"]
q = 4
```

| Iteration | j | q | Swap | Result |
|---|---:|---:|---|---|
| 1 | 0 | 4 | H ↔ o | `["o","e","l","l","H"]` |
| 2 | 1 | 3 | e ↔ l | `["o","l","l","e","H"]` |

After joining:

```python
p[0] = "olleH"
```

### Step 3 — Reverse "World"

```python
chars = ["W", "o", "r", "l", "d"]
q = 4
```

| Iteration | j | q | Swap | Result |
|---|---:|---:|---|---|
| 1 | 0 | 4 | W ↔ d | `["d","o","r","l","W"]` |
| 2 | 1 | 3 | o ↔ l | `["d","l","r","o","W"]` |

After joining:

```python
p[1] = "dlroW"
```

### Step 4 — Combine the Words

```python
p = ["olleH", "dlroW"]
```

```python
return " ".join(p)
```

**Final Output:**

```text
olleH dlroW
```

---

## Simpler Alternative — Python Slicing

After submitting the swapping solution, I learned that the same problem could be solved more simply using Python slicing.

```python
class Solution:
    def reverseWords(self, s: str) -> str:
        words = s.split(" ")

        for i in range(len(words)):
            words[i] = words[i][::-1]

        return " ".join(words)
```

### How This Works

1. Split the sentence into words.
2. Reverse each word using `[::-1]`.
3. Join the reversed words with spaces.

This avoids manually converting strings into character lists and swapping characters using nested loops.

It also reuses the slicing technique I had already learned in earlier problems.

**Important:** This simpler solution was shown to me after my accepted submission. I did not independently discover it during my initial attempt.

---

## Complexity Analysis

Let `n` be the total length of the input string.

### Guided Swapping Approach

**Time Complexity: O(n)**

- Splitting the sentence takes O(n).
- Each character is processed a constant number of times during conversion, swapping, and joining.
- Combining the reversed words takes O(n).

Although the implementation uses nested loops, the inner loop processes the characters of each individual word. The total work across all words is proportional to the input length.

Therefore, the overall time complexity is:

**O(n)**

**Auxiliary Space Complexity: O(n)**

- Splitting creates a list of words.
- Each word is temporarily converted into a character list.
- Reversed strings and the final output require additional memory.

Therefore:

**O(n)**

### Slicing Approach

**Time Complexity: O(n)**

Each word is reversed once, and the total number of characters processed is proportional to `n`.

**Auxiliary Space Complexity: O(n)**

Splitting, slicing, and joining create additional string and list objects.

---

## Comparison of Approaches

| Approach | Time | Extra Space | Implementation |
|---|---|---|---|
| Entire string reversal | O(n) | O(n) | Incorrect for this problem |
| Guided character swapping | O(n) | O(n) | More complex |
| Word-by-word slicing | O(n) | O(n) | Simpler |

Both correct solutions have the same asymptotic complexity.

The slicing approach is easier to understand and maintain in Python.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 29 / 29 |
| Runtime | 13 ms |
| Runtime Beats | 27.03% |
| Memory Usage | 19.69 MB |
| Memory Beats | 71.08% |
| Language | Python 3 |
| Submission Date | November 30, 2026 |

*Runtime and memory percentiles are measurements from this particular submission and may vary between runs.*

---

## What I Learned

1. How to split a sentence into individual words.
2. The difference between reversing a sentence and reversing each word.
3. How to use `.split(" ")` and `" ".join()`.
4. How to convert a string into a list of characters.
5. Why Python strings are immutable.
6. How to swap characters using two positions.
7. Why the placement of statements inside nested loops matters.
8. How recreating a list inside a loop can interfere with earlier changes.
9. How Python slicing can simplify string reversal.
10. Why the simplest correct solution is often preferable to an unnecessarily complicated implementation.

---

## Personal Reflection

I initially attempted to reverse the entire string, but that changed the order of the words.

After identifying that the sentence needed to be split, I tried applying the swapping technique from a previous problem.

I struggled with nested loops, string immutability, character-list conversion, and joining the results.

I received step-by-step guidance but was unable to complete the implementation independently. I eventually requested the complete solution, studied it, and submitted it successfully.

After submission, I learned that the problem could also be solved more simply using Python slicing.

This experience showed me that I need more practice combining Python operations and recognizing when an existing technique can be reused.

My next priority is to strengthen basic string and array operations before attempting more complicated implementations.

**Solution Classification: Heavily guided / solution-provided.**

The accepted submission is valid, but I do not classify this problem as independently solved.