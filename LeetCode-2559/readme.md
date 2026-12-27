# LeetCode 2559 — Count Vowel Strings in Ranges

**Difficulty:** Easy  
**Topic:** Arrays, Strings, Prefix Sum  
**Language:** Python 3  
**Status:** Accepted

## 1. Problem Overview

Given an array of strings `words` and a list of queries, count how many strings in each inclusive range `[l, r]` start and end with a vowel.

The vowels are `a`, `e`, `i`, `o`, and `u`.

For every query, return the number of strings satisfying this condition.

## 2. Approach — Prefix Sum

I used a prefix sum technique to avoid repeatedly checking every word for every query.

My approach:

1. Initialize an empty `prefix` array and a `count` variable.
2. Create a helper function `isVowel()` to check whether a character is a vowel.
3. Traverse each word.
4. If its first and last characters are vowels, increment `count`.
5. Append the cumulative count to `prefix`.
6. Process each query using the prefix array:
   - If `l == 0`, the answer is `prefix[r]`.
   - Otherwise, the answer is `prefix[r] - prefix[l - 1]`.
7. Return the results.

## 3. Python Solution

```python
class Solution:
    def vowelStrings(self, words, queries):
        prefix = []
        res = []
        count = 0

        def isVowel(c):
            return c in 'aeiou'

        for word in words:
            if isVowel(word[0]) and isVowel(word[-1]):
                count += 1
            prefix.append(count)

        for query in queries:
            l, r = query
            if l == 0:
                res.append(prefix[r])
            else:
                res.append(prefix[r] - prefix[l - 1])

        return res
```

## 4. Dry Run

**Input:**

```python
words = ["aba", "bcb", "ece", "aa", "e"]
queries = [[0, 2], [1, 4], [1, 1]]
```

**Step 1: Identify valid vowel strings**

| Index | Word | Valid? | Cumulative count |
|---:|---|---|---:|
| 0 | aba | Yes | 1 |
| 1 | bcb | No | 1 |
| 2 | ece | Yes | 2 |
| 3 | aa | Yes | 3 |
| 4 | e | Yes | 4 |

The resulting prefix array is:

```python
prefix = [1, 1, 2, 3, 4]
```

**Step 2: Process queries**

| Query | Calculation | Answer |
|---|---|---:|
| [0, 2] | prefix[2] = 2 | 2 |
| [1, 4] | prefix[4] - prefix[0] = 4 - 1 | 3 |
| [1, 1] | prefix[1] - prefix[0] = 1 - 1 | 0 |

**Final output:**

```python
[2, 3, 0]
```

## 5. Complexity Analysis

Let `n` be the number of words and `q` be the number of queries.

| Complexity | Value | Explanation |
|---|---|---|
| Time | O(n + q) | One traversal to build the prefix array and one traversal to answer queries. |
| Auxiliary Space | O(n) | The prefix array stores cumulative counts. |
| Output Space | O(q) | The result array stores one answer per query. |

## 6. Submission Results

- **Test Cases:** 94 / 94 Passed
- **Runtime:** 17 ms
- **Runtime Percentile:** Beats 82.62%
- **Memory:** 48.32 MB
- **Memory Percentile:** Beats 51.02%
- **Submission Date:** December 27, 2026

## 7. Problem-Solving Attribution

**Independent solution and implementation.**

I independently developed the prefix-count approach and implemented the solution without using a reference solution.

## 8. What I Learned

- How to use prefix sums with strings instead of numerical arrays.
- How cumulative counts make repeated range queries efficient.
- How to answer inclusive range queries using subtraction.
- How to use a helper function to make condition checking cleaner.

**Key takeaway:** Prefix sums allow us to preprocess information once and answer multiple range queries efficiently.
