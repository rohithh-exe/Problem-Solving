# LeetCode 242 — Valid Anagram

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 242 |
| Difficulty | Easy |
| Language | Python |
| Topics | Strings, Hashing, Frequency Counting |
| Status | Accepted |
| Date Solved | December 14, 2026 |
| Problem Link | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) |

## Problem Statement

Given two strings `s` and `t`, return `True` if `t` is an anagram of `s`, and `False` otherwise.

An anagram is a word formed by rearranging the characters of another word while maintaining the same character frequencies.

## Examples

### Example 1

```python
Input: s = "anagram", t = "nagaram"
Output: True
```

### Example 2

```python
Input: s = "rat", t = "car"
Output: False
```

### Example 3

```python
Input: s = "aab", t = "abb"
Output: False
```

Although both strings contain the same distinct characters, their character frequencies are different.

## Constraints

- `1 <= s.length, t.length <= 5 * 10^4`
- Both strings consist of lowercase English letters.

---

## Approach — Dictionary-Based Frequency Counting

### Initial Thought Process

While attempting Group Anagrams, I understood that two strings are anagrams only when every character occurs the same number of times in both strings.

Since I had already practiced frequency counting using dictionaries, I decided to create two separate dictionaries to store the character frequencies of both strings.

Instead of comparing the characters individually or rearranging the strings, I directly compared the two dictionaries.

Python dictionary equality checks whether both dictionaries contain the same keys and corresponding values, regardless of their insertion order.

## Algorithm

1. Initialize two empty dictionaries, `freqs` and `freqt`.
2. Traverse the first string `s`.
3. If a character already exists in `freqs`, increment its frequency.
4. Otherwise, initialize its frequency to `1`.
5. Repeat the same process for the second string `t` using `freqt`.
6. Compare both dictionaries.
7. Return the result of the comparison.

## Python Solution

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        freqs = {}
        freqt = {}

        for i in s:
            if i in freqs:
                freqs[i] += 1
            else:
                freqs[i] = 1

        for j in t:
            if j in freqt:
                freqt[j] += 1
            else:
                freqt[j] = 1

        return freqs == freqt
```

## Dry Run

### Input

```python
s = "anagram"
t = "nagaram"
```

### Step 1 — Count the characters in `s`

| Iteration | Character | Dictionary |
|---:|---|---|
| 1 | a | `{'a': 1}` |
| 2 | n | `{'a': 1, 'n': 1}` |
| 3 | a | `{'a': 2, 'n': 1}` |
| 4 | g | `{'a': 2, 'n': 1, 'g': 1}` |
| 5 | r | `{'a': 2, 'n': 1, 'g': 1, 'r': 1}` |
| 6 | a | `{'a': 3, 'n': 1, 'g': 1, 'r': 1}` |
| 7 | m | `{'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1}` |

### Step 2 — Count the characters in `t`

| Iteration | Character | Dictionary |
|---:|---|---|
| 1 | n | `{'n': 1}` |
| 2 | a | `{'n': 1, 'a': 1}` |
| 3 | g | `{'n': 1, 'a': 1, 'g': 1}` |
| 4 | a | `{'n': 1, 'a': 2, 'g': 1}` |
| 5 | r | `{'n': 1, 'a': 2, 'g': 1, 'r': 1}` |
| 6 | a | `{'n': 1, 'a': 3, 'g': 1, 'r': 1}` |
| 7 | m | `{'n': 1, 'a': 3, 'g': 1, 'r': 1, 'm': 1}` |

### Step 3 — Compare both dictionaries

```python
freqs = {'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1}
freqt = {'n': 1, 'a': 3, 'g': 1, 'r': 1, 'm': 1}
```

Although the insertion order is different, both dictionaries contain identical keys and values.

```python
freqs == freqt
```

### Output

```python
True
```

## Visual Representation

```text
     s = "anagram"           t = "nagaram"
           |                       |
           v                       v
    Frequency Counting      Frequency Counting
           |                       |
           v                       v
     +-----------+           +-----------+
     | a : 3     |           | n : 1     |
     | n : 1     |           | a : 3     |
     | g : 1     |           | g : 1     |
     | r : 1     |           | r : 1     |
     | m : 1     |           | m : 1     |
     +-----------+           +-----------+
           |                       |
           +-----------+-----------+
                       |
                       v
              Compare Dictionaries
                       |
                       v
                     True
```

## Why This Approach Works

Two strings are anagrams if and only if every character appears the same number of times in both strings.

The frequency dictionaries store exactly this information.

If both dictionaries are equal, every character in the first string has the same frequency in the second string. Therefore, the strings are anagrams.

If any character is missing or has a different frequency, the dictionaries will not be equal, and the function returns `False`.

## Concepts Used

### Dictionary Membership

```python
if i in freqs:
```

Checks whether the character already exists in the dictionary.

### Frequency Counting

```python
freqs[i] += 1
```

Increments the frequency of an existing character.

```python
freqs[i] = 1
```

Initializes the frequency when a character appears for the first time.

### Dictionary Comparison

```python
return freqs == freqt
```

Compares the keys and their corresponding values directly and returns a Boolean result.

## Complexity Analysis

Let:

- `n` be the length of string `s`.
- `m` be the length of string `t`.

### Time Complexity

| Operation | Complexity |
|---|---|
| Frequency counting of `s` | O(n) |
| Frequency counting of `t` | O(m) |
| Dictionary comparison | O(1) under the given alphabet constraint |
| Overall | O(n + m) |

Both strings are traversed once, and dictionary insertion and lookup take constant time on average.

Since the input contains only lowercase English letters, dictionary comparison involves at most 26 distinct characters.

```text
Time Complexity: O(n + m)
```

When both strings have equal length:

```text
Time Complexity: O(n)
```

### Space Complexity

Two dictionaries are used to store character frequencies.

For an unrestricted character set, the general upper bound is:

```text
O(n + m)
```

However, both strings contain only lowercase English letters. Each dictionary can therefore contain at most 26 entries.

```text
O(26 + 26)
= O(52)
= O(1)
```

**Final auxiliary space complexity: O(1)** under the given constraints.

## Edge Cases

| Input `s` | Input `t` | Expected Output | Reason |
|---|---|---|---|
| `"anagram"` | `"nagaram"` | True | Identical frequencies |
| `"rat"` | `"car"` | False | Different characters |
| `"a"` | `"a"` | True | Identical single character |
| `"a"` | `"aa"` | False | Different lengths |
| `"aab"` | `"abb"` | False | Different frequencies |
| `"aaaa"` | `"aaaa"` | True | Repeated identical characters |
| `"abc"` | `"cba"` | True | Different character order |
| `"abc"` | `"abd"` | False | Different character |

## Mistakes and Observations

I completed the implementation correctly on my first attempt without requiring any code corrections.

However, during my earlier attempt at Group Anagrams, I considered using ASCII values and character membership to identify anagrams.

I understood why these approaches were insufficient:

- Equal ASCII sums do not guarantee identical character frequencies.
- Character membership does not account for repeated occurrences.
- Identical string lengths alone do not guarantee that two strings are anagrams.

I also initially considered the space complexity to be linear. After reviewing the constraints, I understood that the fixed alphabet size limits the auxiliary space requirement to `O(1)`.

## Possible Improvements

The solution can include an early length check.

```python
if len(s) != len(t):
    return False
```

This would avoid unnecessary frequency counting when the strings have different lengths.

Another possible improvement is using a single dictionary to increment frequencies for the first string and decrement frequencies for the second string.

These are possible alternatives to explore later. My submitted solution uses two separate dictionaries.

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 56/56 |
| Runtime | 13 ms |
| Runtime Beats | 50.19% |
| Memory Usage | 19.42 MB |
| Memory Beats | 45.54% |
| Language | Python 3 |
| Time Complexity | O(n + m) |
| Auxiliary Space Complexity | O(1) |
| Submission Date | December 14, 2026 |
| Submission Time | 10:07 PM |

## Key Learnings

- Applying frequency counting to strings.
- Comparing dictionaries without considering insertion order.
- Understanding the importance of character frequencies in anagrams.
- Handling repeated characters correctly.
- Combining previously learned concepts to solve a new problem.
- Analyzing space complexity based on input constraints.
- Recognizing when simpler solutions are sufficient.

## Personal Takeaway

I initially struggled with Group Anagrams because I was finding it difficult to combine frequency counting with the grouping process.

Solving Valid Anagram helped me strengthen the underlying concept before attempting the more complex problem again.

I developed the implementation independently using two dictionaries and completed it correctly on my first attempt.

This problem helped me understand the importance of strengthening individual concepts before combining them in Medium-level problems.

## Conclusion

I solved Valid Anagram using dictionary-based frequency counting. The solution achieves linear time complexity and constant auxiliary space under the given constraints.

This problem strengthened my understanding of hashing, string manipulation and dictionary comparison while building a better foundation for solving Group Anagrams.