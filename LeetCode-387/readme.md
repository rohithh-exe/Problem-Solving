# LeetCode 387 — First Unique Character in a String

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 387 |
| Difficulty | Easy |
| Language | Python |
| Topics | Strings, Hashing, Frequency Counting |
| Status | Accepted |
| Date Solved | December 15, 2026 |
| Problem Link | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) |

## Problem Statement

Given a string `s`, find the first non-repeating character and return its index.

If no non-repeating character exists, return `-1`.

## Examples

### Example 1

```python
Input: s = "leetcode"
Output: 0
```

The character `l` appears only once and is located at index `0`.

### Example 2

```python
Input: s = "loveleetcode"
Output: 2
```

The character `v` is the first non-repeating character and is located at index `2`.

### Example 3

```python
Input: s = "aabb"
Output: -1
```

Every character appears more than once.

## Constraints

- `1 <= s.length <= 10^5`
- The string consists of lowercase English letters.

---

## Approach — Dictionary-Based Frequency Counting

### Initial Thought Process

Since I had already solved several frequency-counting problems using dictionaries, I decided to apply the same technique to identify the first non-repeating character.

My idea was to count the occurrences of every character and then traverse the frequency dictionary to find the first character whose frequency is exactly one.

Python dictionaries preserve insertion order, which means the characters are stored in the order of their first appearance in the original string.

Once I identify the first unique character, I can use the `index()` method to find its position in the original string.

If no unique character exists, the result remains `-1`.

## Algorithm

1. Initialize an empty dictionary named `freq`.
2. Initialize `result` to `-1`.
3. Traverse every character in the input string.
4. If the character already exists in the dictionary, increment its frequency.
5. Otherwise, initialize its frequency to `1`.
6. Traverse the frequency dictionary in insertion order.
7. Check whether the current character has a frequency of `1`.
8. If found, retrieve its original index using `s.index()`.
9. Store the index in `result` and terminate the loop.
10. Return `result`.

## Python Solution

```python
class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        result = -1
        for i in s:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        for j in freq:
            if freq[j] == 1:
                result = s.index(j)
                break
        return result
```

## Dry Run

### Input

```python
s = "loveleetcode"
```

### Step 1 — Initialize Variables

```python
freq = {}
result = -1
```

### Step 2 — Frequency Counting

| Index | Character | Updated Frequency |
|---:|---|---|
| 0 | l | `{'l': 1}` |
| 1 | o | `{'l': 1, 'o': 1}` |
| 2 | v | `{'l': 1, 'o': 1, 'v': 1}` |
| 3 | e | `{'l': 1, 'o': 1, 'v': 1, 'e': 1}` |
| 4 | l | `l: 2` |
| 5 | e | `e: 2` |
| 6 | e | `e: 3` |
| 7 | t | `t: 1` |
| 8 | c | `c: 1` |
| 9 | o | `o: 2` |
| 10 | d | `d: 1` |
| 11 | e | `e: 4` |

Final frequency dictionary:

```python
freq = {
    'l': 2,
    'o': 2,
    'v': 1,
    'e': 4,
    't': 1,
    'c': 1,
    'd': 1
}
```

### Step 3 — Identify the First Unique Character

| Iteration | Character | Frequency | Action |
|---:|---|---:|---|
| 1 | l | 2 | Continue |
| 2 | o | 2 | Continue |
| 3 | v | 1 | Find index and break |

The first character with a frequency of one is `v`.

```python
result = s.index('v')
```

```python
result = 2
```

### Step 4 — Return the Result

```python
return result
```

### Final Output

```python
2
```

## Visual Representation

```text
       Input: "loveleetcode"
                 |
                 v
         Frequency Counting
                 |
                 v
       +-----------+-----------+
       | Character | Frequency |
       +-----------+-----------+
       |     l     |     2     |
       |     o     |     2     |
       |     v     |     1     | <-- First unique
       |     e     |     4     |
       |     t     |     1     |
       |     c     |     1     |
       |     d     |     1     |
       +-----------+-----------+
                 |
                 v
           s.index('v')
                 |
                 v
             Return 2
```

## Mistakes Faced During Implementation

### 1. Returning a Result Before Completing the Search

My initial implementation was:

```python
for j in freq:
    if freq[j] == 1:
        print(s.index(j))
        break
    else:
        print(0)
```

The problem with this implementation was that it printed `0` whenever a repeated character was encountered.

### Failing Test Case

```python
s = "aab"
```

Frequency dictionary:

```python
freq = {'a': 2, 'b': 1}
```

During the first iteration, the character `a` has a frequency of two. Therefore, the `else` block prints `0`.

During the second iteration, the character `b` has a frequency of one, so its index is printed.

Actual output:

```text
0
2
```

Expected output:

```text
2
```

Replacing these print statements directly with return statements would also produce an incorrect result because the function would terminate before checking the remaining characters.

### 2. Handling the Absence of Unique Characters

The problem also requires returning `-1` when no unique character exists.

I corrected my implementation by initializing a default result:

```python
result = -1
```

I then updated the result only when a unique character was found.

```python
for j in freq:
    if freq[j] == 1:
        result = s.index(j)
        break
```

Finally:

```python
return result
```

This ensures that the function returns the correct index when a unique character exists and `-1` otherwise.

After reviewing the failing test case, I was able to correct the implementation without requiring the complete solution.

---

## Concepts Used

### Dictionary Membership

```python
if i in freq:
```

Checks whether the current character already exists in the frequency dictionary.

### Frequency Counting

```python
freq[i] += 1
```

Increments the frequency of an existing character.

```python
freq[i] = 1
```

Initializes the frequency of a newly encountered character.

### Dictionary Insertion Order

Python dictionaries preserve insertion order in Python 3.7 and later.

For example:

```python
s = "aabdc"

freq = {'a': 2, 'b': 1, 'd': 1, 'c': 1}
```

The character `b` appears before `d` and `c` in the dictionary because it appeared earlier in the original string.

Therefore, traversing the dictionary allows me to identify the first unique character correctly.

### String Index Method

```python
s.index(j)
```

Returns the index of the first occurrence of the specified character.

Since the selected character appears exactly once, this returns its unique position in the original string.

### Default Result Initialization

```python
result = -1
```

Handles cases where no valid character is found without requiring additional conditions.

### Loop Termination

```python
break
```

Terminates the dictionary traversal immediately after identifying the first unique character.

## Why This Approach Works

The frequency dictionary stores the exact number of occurrences of every distinct character.

A character is non-repeating if and only if its frequency equals one.

Because the dictionary preserves the order in which characters first appeared, the first dictionary entry with a frequency of one must also be the first non-repeating character in the original string.

The `index()` method retrieves its position.

If no character satisfies the frequency condition, the default value of `-1` remains unchanged.

Therefore, the algorithm correctly handles both possible outcomes.

## Complexity Analysis

Let:

- `n` be the length of the input string.
- `m` be the number of distinct characters.

### Time Complexity

| Operation | Complexity |
|---|---|
| Frequency counting | O(n) |
| Dictionary traversal | O(m) |
| Finding the character index | O(n) |
| Returning the result | O(1) |

The overall time complexity is:

```text
O(n + m + n)
= O(2n + m)
= O(n)
```

**Final Time Complexity: O(n)**

### Why `index()` Does Not Make the Solution O(n²)

Although `s.index()` is placed inside a loop, it executes at most once because the loop terminates immediately afterward.

```python
for j in freq:
    if freq[j] == 1:
        result = s.index(j)
        break
```

Therefore, the index search does not introduce quadratic time complexity.

### Best and Worst Cases

| Case | Time Complexity |
|---|---|
| Best case | O(n) |
| Worst case | O(n) |

Even if the first character is unique, the initial frequency-counting loop must traverse the entire string.

### Space Complexity

The frequency dictionary stores one entry for every distinct character.

For an unrestricted character set:

```text
Space Complexity: O(m)
```

In the worst case, this could be `O(n)`.

However, the problem restricts the input to 26 lowercase English letters. Therefore, the dictionary can contain at most 26 entries.

```text
O(26) = O(1)
```

The remaining variables require constant space.

**Final Auxiliary Space Complexity: O(1)**

## Edge Cases

| Input | Expected Output | Scenario |
|---|---:|---|
| `"leetcode"` | 0 | First character is unique |
| `"loveleetcode"` | 2 | Unique character in the middle |
| `"aabb"` | -1 | No unique characters |
| `"aab"` | 2 | Last character is unique |
| `"a"` | 0 | Single character |
| `"aaaaa"` | -1 | All characters are identical |
| `"abcdef"` | 0 | All characters are unique |
| `"aabbc"` | 4 | Unique character at the end |
| `"aabbccddee"` | -1 | Multiple repeated characters |
| `"zazb"` | 1 | Multiple unique characters |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 107/107 |
| Runtime | 47 ms |
| Runtime Beats | 84.43% |
| Memory Usage | 19.28 MB |
| Memory Beats | 97.03% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| Submission Date | December 15, 2026 |
| Submission Time | 9:46 PM |

## Performance Analysis

The submitted solution achieved a runtime of 47 ms and a memory usage of 19.28 MB.

The approach achieves linear time complexity while maintaining constant auxiliary space under the given character constraints.

Using dictionary insertion order allowed me to identify the first unique character without explicitly traversing every character again.

The solution also avoids unnecessary sorting and additional data structures.

## Possible Alternative Approach

Another approach would be to count character frequencies and then traverse the original string using `enumerate()`.

During the second traversal, the index of the first character with a frequency of one can be returned directly.

This would eliminate the separate `index()` operation while maintaining the same overall time and auxiliary space complexities.

However, my submitted solution already achieves the required asymptotic efficiency, so I retained my original implementation.

## Comparison With Previously Solved Problems

| Problem | Application of Frequency Counting |
|---|---|
| #1748 — Sum of Unique Elements | Sum elements appearing once |
| #1207 — Unique Number of Occurrences | Compare element frequencies |
| #347 — Top K Frequent Elements | Identify the most frequent elements |
| #242 — Valid Anagram | Compare character frequencies |
| #451 — Sort Characters By Frequency | Arrange characters by frequency |
| #387 — First Unique Character in a String | Identify the first character appearing once |

## Key Learnings

- Applying dictionary-based frequency counting independently.
- Understanding how Python dictionaries preserve insertion order.
- Using the string `index()` method.
- Handling unsuccessful searches using default values.
- Avoiding premature termination during traversal.
- Using failing test cases to identify logical mistakes.
- Analyzing operations inside loops based on their actual execution count.
- Understanding how a fixed character set affects auxiliary space complexity.
- Recognizing when an existing solution does not require further optimization.

## Personal Takeaway

I applied frequency counting, which I had already practiced through several Easy and Medium problems.

My initial implementation contained an incorrect `else` condition that produced unnecessary output before identifying the first unique character.

After reviewing the failing test case, I corrected the logic independently by initializing the result to `-1` and updating it only when a valid character was found.

This problem also helped me understand that placing an operation inside a loop does not necessarily increase the overall complexity to quadratic time.

I was able to reuse my existing knowledge and complete the solution without learning another algorithm.

## Conclusion

I solved First Unique Character in a String using dictionary-based frequency counting and insertion-order traversal.

The solution achieves `O(n)` time complexity and `O(1)` auxiliary space complexity under the given constraints.

This problem further strengthened my understanding of dictionaries, frequency counting, string manipulation and logical debugging.