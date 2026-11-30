# LeetCode 2114 — Maximum Number of Words Found in Sentences

**Difficulty:** Easy  
**Topics:** Array, String  
**Language:** Python 3  
**Problem Link:** https://leetcode.com/problems/maximum-number-of-words-found-in-sentences/

## Problem Description

Given an array of strings `sentences`, return the maximum number of words that appear in a single sentence.

Each sentence consists of words separated by exactly one space. There are no leading or trailing spaces.

### Example 1

**Input:**

```python
sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
]
```

**Output:**

```python
6
```

**Explanation:**

- First sentence: 5 words
- Second sentence: 4 words
- Third sentence: 6 words

The maximum word count is `6`.

### Example 2

**Input:**

```python
sentences = [
    "please wait",
    "continue to fight",
    "continue to win"
]
```

**Output:**

```python
3
```

---

## My Problem-Solving Journey

### Attempt 1 — Using split(), len(), and max()

I independently developed my first solution using Python's built-in string and list operations.

My idea was:

1. Traverse every sentence.
2. Split each sentence into words.
3. Count the words using `len()`.
4. Store each word count in a list.
5. Find the maximum using `max()`.

**My original code:**

```python
sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
]

c = []

for i in range(len(sentences)):
    c.append(len(sentences[i].split()))

print(max(c))
```

**Output:**

```text
6
```

This solution was correct.

However, it stored every sentence's word count in a separate list, even though only the maximum count was needed.

### Attempt 2 — Tracking the Maximum Directly

After discussing how to reduce extra memory, I realized that I could maintain a single variable instead of storing every count.

**My second implementation:**

```python
sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
]

q = 0

for i in range(len(sentences)):
    if len(sentences[i].split()) > q:
        q = len(sentences[i].split())

print(q)
```

**Output:**

```text
6
```

This eliminated the additional list of word counts.

However, I was calling `.split()` twice for the same sentence whenever the condition was true.

### Attempt 3 — Avoiding Repeated Calculations

I improved the implementation by calculating the word count only once per sentence.

```python
sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
]

q = 0

for i in range(len(sentences)):
    b = len(sentences[i].split())

    if b > q:
        q = b

print(q)
```

This version was clearer and avoided unnecessary repeated splitting.

However, `.split()` still created a temporary list of words for each sentence.

### Attempt 4 — Counting Spaces Instead of Splitting

I then learned an important observation about the problem constraints:

**Every sentence contains words separated by exactly one space.**

Therefore:

\[
\text{Number of words} = \text{Number of spaces} + 1
\]

For example:

```text
"hello world python"
```

This sentence contains:

- 2 spaces
- 3 words

Python's `.count(" ")` method can count the spaces without creating a list of words.

I applied this idea to my solution.

My first attempt was:

```python
sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
]

for i in range(len(sentences)):
    b = sentences[i].count(" ") + 1

print(b)
```

This contained a logical mistake.

The variable `b` was overwritten during every iteration, and the code printed only the word count of the last sentence.

It happened to produce the correct result for the example because the final sentence contained the most words.

After identifying this mistake, I restored the maximum-tracking logic.

### Final Optimization — Combining Space Counting and Maximum Tracking

```python
sentences = [
    "alice and bob love leetcode and he is gay",
    "i think so too",
    "this is great thanks very much"
]

q = 0

for i in range(len(sentences)):
    b = sentences[i].count(" ") + 1

    if b > q:
        q = b

print(q)
```

**Output:**

```text
8
```

This implementation uses only two integer variables to track the current word count and the maximum word count.

It avoids creating temporary lists with `.split()`.

I then adapted the same logic to the LeetCode function and submitted it successfully.

---

## My Final Accepted Solution

```python
class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        q = 0

        for i in range(len(sentences)):
            b = sentences[i].count(" ") + 1

            if b > q:
                q = b

        return q
```

**Submission Status: Accepted — 90 / 90 test cases passed**

---

## Explanation of My Solution

### Step 1 — Initialize the Maximum

```python
q = 0
```

The variable `q` stores the maximum word count found so far.

Initially, no sentences have been processed, so the maximum is set to zero.

### Step 2 — Traverse Every Sentence

```python
for i in range(len(sentences)):
```

The loop visits every sentence in the input list.

### Step 3 — Count the Words

```python
b = sentences[i].count(" ") + 1
```

The `.count(" ")` method counts the spaces in the current sentence.

Since each pair of adjacent words is separated by exactly one space, the number of words is one more than the number of spaces.

### Step 4 — Update the Maximum

```python
if b > q:
    q = b
```

If the current sentence contains more words than the previously recorded maximum, update `q`.

Otherwise, keep the existing maximum.

### Step 5 — Return the Answer

```python
return q
```

After processing all sentences, `q` contains the maximum number of words found in any sentence.

---

## Dry Run

**Input:**

```python
sentences = [
    "alice and bob love leetcode",
    "i think so too",
    "this is great thanks very much"
]
```

Initially:

```python
q = 0
```

| Iteration | Sentence | Spaces | Word Count `b` | Maximum `q` |
|---|---|---:|---:|---:|
| 1 | alice and bob love leetcode | 4 | 5 | 5 |
| 2 | i think so too | 3 | 4 | 5 |
| 3 | this is great thanks very much | 5 | 6 | 6 |

**Final output:**

```python
6
```

---

## Complexity Analysis

Let:

- `k` be the number of sentences.
- `N` be the total number of characters across all sentences.
- `L` be the length of the longest sentence.

### Time Complexity — O(N)

The outer loop processes each sentence once.

For each sentence, `.count(" ")` scans its characters to count spaces.

Across all sentences, the total number of characters examined is `N`.

Therefore:

**Time Complexity = O(N)**

### Auxiliary Space Complexity — O(1)

The algorithm uses only:

```python
q
b
i
```

These are integer variables.

No additional list or string is created to store the words.

Therefore:

**Auxiliary Space Complexity = O(1)**

---

## Comparison of My Approaches

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Store counts using `.split()` and a list | O(N) | O(N) worst case |
| Track maximum with repeated `.split()` | O(N) | O(L) |
| Calculate `.split()` only once per sentence | O(N) | O(L) |
| Count spaces and track maximum | **O(N)** | **O(1)** |

The final approach eliminates unnecessary temporary lists while maintaining linear time complexity.

---

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 90 / 90 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 19.14 MB |
| Memory Beats | 69.79% |
| Language | Python 3 |
| Submission Date | November 30, 2026 |

*The reported 0 ms runtime is a measurement rounded to LeetCode's displayed precision. It does not mean the algorithm literally takes zero time.*

---

## What I Learned

1. How to split sentences into words using `.split()`.
2. How to count words using `len()`.
3. How to find the maximum value using `max()`.
4. How to replace a list of counts with a single maximum-tracking variable.
5. Why calculating the same expression repeatedly can be inefficient.
6. How to count occurrences of a character using `.count()`.
7. How problem constraints can reveal a simpler algorithm.
8. Why the number of words equals the number of spaces plus one for this problem.
9. How to reduce auxiliary space from O(N) to O(1).
10. How to identify logical errors that accidentally produce correct results for particular test cases.

---

## Personal Reflection

I solved the original problem independently using `.split()`, `len()`, and `max()`.

My first solution was correct, but it stored every sentence's word count in an additional list.

During optimization, I learned to maintain a running maximum and avoid repeated calculations.

I then explored counting spaces instead of splitting sentences, which reduced the auxiliary space to O(1).

I initially forgot to preserve the maximum-tracking logic, but after identifying the issue, I corrected my implementation.

My final solution passed all 90 test cases and achieved a reported runtime of 0 ms.

This problem helped me understand that optimization does not always require a complicated algorithm. Sometimes, carefully using the problem constraints can lead to a simpler and more memory-efficient solution.

**Solution Classification: Independently developed initial solution with guided optimization.**

I implemented the improvements myself after receiving conceptual guidance.