# LeetCode 2000 — Reverse Prefix of Word

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 2000 |
| Difficulty | Easy |
| Language | Python |
| Topics | Strings, Two Pointers, Reversal |
| Approach | List Conversion and Two-Pointer Swapping |
| Status | Accepted |
| Date Solved | December 21, 2026 |
| Problem Link | [Reverse Prefix of Word](https://leetcode.com/problems/reverse-prefix-of-word/) |

## Problem Statement

Given a string `word` and a character `ch`, reverse the segment of `word` starting from index `0` through the first occurrence of `ch`, inclusive.

If the character `ch` does not exist in `word`, return the original string.

The remaining characters after the first occurrence of `ch` must remain unchanged.

## Examples

### Example 1

```python
Input: word = "abcdefd", ch = "d"
Output: "dcbaefd"
```

Explanation:

```text
Original string: abcdefd
Prefix:          abcd
Reversed prefix: dcba
Remaining part:  efd

Final result:    dcbaefd
```

### Example 2

```python
Input: word = "xyxzxe", ch = "z"
Output: "zxyxxe"
```

### Example 3

```python
Input: word = "abcd", ch = "z"
Output: "abcd"
```

Since `z` does not exist in the string, the original string is returned.

## Constraints

- `1 <= word.length <= 250`
- `word` consists of lowercase English letters.
- `ch` is a lowercase English letter.

---

## Initial Thought Process

After practicing two-pointer techniques in array manipulation and reversal problems, I recognized that the same concept could be applied to reverse a specific portion of a string.

My initial approach was to identify the first occurrence of `ch` using a counter called `c`.

Once the required position was identified, I planned to swap characters from the beginning of the string with characters from the end of the prefix.

After every swap, the left pointer would move towards the right and the right pointer would move towards the left.

I also included a membership condition to handle situations where the character does not exist in the string.

I independently developed the initial searching and reversal logic.

## Initial Implementation

```python
word = "abcdefd"
ch = "d"
c = 0

if ch not in word:
    print(word)
else:
    for i in word:
        if i == ch:
            break
        else:
            c += 1

    for i in range(c//2):
        word[i], word[c] = word[c], word[i]
        c -= 1

print(word)
```

## Mistakes in the Initial Implementation

### 1. Attempting to Modify an Immutable String

My initial implementation attempted to swap characters directly.

```python
word[i], word[c] = word[c], word[i]
```

This resulted in:

```text
TypeError: 'str' object does not support item assignment
```

Python strings are immutable, meaning their individual characters cannot be modified directly after creation.

I recognized that string immutability was the reason for the error.

### Correction

Convert the string into a mutable list before performing swaps.

```python
word = list(word)
```

For example:

```python
word = "abcdefd"
word = list(word)
```

Result:

```python
['a','b','c','d','e','f','d']
```

Individual elements can now be modified.

### 2. Incorrect Number of Swapping Iterations

My original loop condition was:

```python
for i in range(c // 2):
```

However, `c` represents the index of the first occurrence of `ch`, not the length of the prefix.

For example:

```text
Prefix = "abcd"
Last index = 3
Prefix length = 4
Required swaps = 2
```

The original calculation produces:

```text
3 // 2 = 1
```

Only one swap would occur, producing an incorrectly reversed prefix.

The corrected calculation is:

```python
for i in range((c + 1) // 2):
```

For the same example:

```text
(3 + 1) // 2
= 4 // 2
= 2
```

This ensures that the correct number of swaps is performed.

### 3. Converting the List Back Into a String

After performing the reversal, the result remains a list of characters.

However, the problem requires a string.

The list is converted back into a string using:

```python
return "".join(word)
```

### 4. Avoiding Duplicate Output

The original implementation contained a `print()` statement inside the membership condition and another after the conditional block.

If the character was absent, the original string would be printed twice.

Returning the original string immediately avoids this issue.

```python
if ch not in word:
    return word
```

---

## Final Approach — Two-Pointer Prefix Reversal

The solution consists of four main stages:

1. Check whether the required character exists.
2. Find the index of its first occurrence.
3. Reverse the prefix using two-pointer swapping.
4. Convert the modified character list back into a string.

## Variables Used

| Variable | Purpose |
|---|---|
| `word` | Original string, later converted into a character list |
| `ch` | Character defining the end of the prefix |
| `c` | First occurrence index and right reversal pointer |
| `i` | Traversal variable and left reversal pointer |

## Understanding the Implementation

### Step 1 — Initialize the Counter

```python
c = 0
```

The counter initially represents index zero.

### Step 2 — Check Character Membership

```python
if ch not in word:
    return word
```

If the character is absent, no reversal is required.

The function returns immediately.

### Step 3 — Convert the String Into a List

```python
word = list(word)
```

Lists are mutable and allow direct element assignments.

### Step 4 — Find the First Occurrence

```python
for i in word:
    if i == ch:
        break
    else:
        c += 1
```

The counter increases for every character encountered before `ch`.

When the first occurrence of `ch` is found, the loop terminates.

Therefore, `c` stores its index.

### Step 5 — Reverse the Prefix

```python
for i in range((c + 1) // 2):
    word[i], word[c] = word[c], word[i]
    c -= 1
```

The variable `i` moves from the beginning of the prefix towards its center.

The variable `c` moves from the end of the prefix towards its center.

Each iteration swaps two characters.

Only half of the prefix needs to be traversed because each swap correctly positions two characters.

### Step 6 — Return the Result

```python
return "".join(word)
```

The modified character list is joined into a string without separators.

## Algorithm

1. Initialize `c = 0`.
2. Check whether `ch` exists in `word`.
3. If it does not exist, return `word`.
4. Convert `word` into a list of characters.
5. Traverse the list until the first occurrence of `ch`.
6. Increment `c` for each character before the first occurrence.
7. Calculate the required number of swaps using `(c + 1) // 2`.
8. Swap the left and right prefix characters.
9. Decrement the right pointer after every swap.
10. Join the character list and return the resulting string.

## Python Solution

```python
class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        c = 0

        if ch not in word:
            return word
        else:
            word = list(word)

            for i in word:
                if i == ch:
                    break
                else:
                    c += 1

            for i in range((c + 1) // 2):
                word[i], word[c] = word[c], word[i]
                c -= 1

            return "".join(word)
```

---

## Complete Step-by-Step Dry Run

### Input

```python
word = "abcdefd"
ch = "d"
```

### Initialization

```python
c = 0
```

### Phase 1 — Membership Checking

Evaluate:

```text
ch not in word

"d" not in "abcdefd"

False
```

The character exists in the string.

The `else` block executes.

### Phase 2 — List Conversion

```python
word = list(word)
```

Result:

```python
['a','b','c','d','e','f','d']
```

```text
Index:       0   1   2   3   4   5   6
Characters: [a,  b,  c,  d,  e,  f,  d]
```

### Phase 3 — Finding the First Occurrence

Execute:

```python
for i in word:
    if i == ch:
        break
    else:
        c += 1
```

#### Iteration 1

```python
i = 'a'
c = 0
```

Evaluate:

```text
'a' == 'd'
False
```

The `else` block executes.

```text
c = 0 + 1
c = 1
```

#### Iteration 2

```python
i = 'b'
c = 1
```

Evaluate:

```text
'b' == 'd'
False
```

Update:

```text
c = 1 + 1
c = 2
```

#### Iteration 3

```python
i = 'c'
c = 2
```

Evaluate:

```text
'c' == 'd'
False
```

Update:

```text
c = 2 + 1
c = 3
```

#### Iteration 4

```python
i = 'd'
c = 3
```

Evaluate:

```text
'd' == 'd'
True
```

Execute:

```python
break
```

The loop terminates immediately.

The `else` block is skipped, and `c` remains unchanged.

### Search Result

```python
c = 3
```

The first occurrence of `d` is at index `3`.

```text
Index:       0   1   2   3   4   5   6
Characters: [a,  b,  c,  d,  e,  f,  d]
             |----------|   |-------|
                 Prefix       Suffix
```

The second occurrence of `d` at index `6` is not considered.

### Search Execution Table

| Iteration | Current Character | `i == ch` | `c` Before | `c` After | Action |
|---:|---|---|---:|---:|---|
| 1 | a | False | 0 | 1 | Increment |
| 2 | b | False | 1 | 2 | Increment |
| 3 | c | False | 2 | 3 | Increment |
| 4 | d | True | 3 | 3 | Break |

---

## Phase 4 — Prefix Reversal

The reversal loop is:

```python
for i in range((c + 1) // 2):
```

Substitute `c = 3`:

```text
range((3 + 1) // 2)

range(4 // 2)

range(2)
```

Therefore, the loop generates indices `0` and `1`.

Although `c` changes during the reversal, Python evaluates the `range()` expression before starting the loop.

The number of iterations remains two.

### Reversal Iteration 1

**Current state:**

```python
i = 0
c = 3
word = ['a','b','c','d','e','f','d']
```

Execute:

```python
word[i], word[c] = word[c], word[i]
```

Substitute the indices:

```python
word[0], word[3] = word[3], word[0]
```

Values being swapped:

```text
word[0] = 'a'
word[3] = 'd'
```

Array transformation:

```text
Before:

[a, b, c, d, e, f, d]
 ^        ^
 i        c

After:

[d, b, c, a, e, f, d]
```

Update the right pointer:

```text
c -= 1

c = 3 - 1

c = 2
```

**State after iteration 1:**

```python
word = ['d','b','c','a','e','f','d']
c = 2
```

The outermost characters of the prefix have been reversed.

### Reversal Iteration 2

**Current state:**

```python
i = 1
c = 2
word = ['d','b','c','a','e','f','d']
```

Execute:

```python
word[i], word[c] = word[c], word[i]
```

Substitute the indices:

```python
word[1], word[2] = word[2], word[1]
```

Values being swapped:

```text
word[1] = 'b'
word[2] = 'c'
```

Array transformation:

```text
Before:

[d, b, c, a, e, f, d]
    ^  ^
    i  c

After:

[d, c, b, a, e, f, d]
```

Update the right pointer:

```text
c -= 1

c = 2 - 1

c = 1
```

**State after iteration 2:**

```python
word = ['d','c','b','a','e','f','d']
c = 1
```

The prefix has been completely reversed.

### Loop Termination

The two iterations generated by `range(2)` have been completed.

No further swaps occur.

### Phase 5 — String Reconstruction

Execute:

```python
return "".join(word)
```

Substitute the character list:

```python
"".join(['d','c','b','a','e','f','d'])
```

### Final Output

```python
"dcbaefd"
```

## Reversal Execution Table

| Iteration | `i` | `c` Before | Characters Swapped | Result | `c` After |
|---:|---:|---:|---|---|---:|
| 1 | 0 | 3 | a and d | `dbcaefd` | 2 |
| 2 | 1 | 2 | b and c | `dcbaefd` | 1 |

---

## Visual Representation

```text
Original string:

[a, b, c, d, e, f, d]
 ^        ^
 L        R

Swap a and d:

[d, b, c, a, e, f, d]
    ^  ^
    L  R

Swap b and c:

[d, c, b, a, e, f, d]

Final string:

dcbaefd
```

Only the characters inside the prefix are modified.

The remaining suffix `efd` stays unchanged.

## Understanding String Immutability

In Python, strings cannot be modified through index assignment.

```python
word = "abc"
word[0] = "z"
```

This raises a `TypeError`.

However, lists support index assignment.

```python
word = list("abc")
word[0] = "z"
```

Result:

```python
['z','b','c']
```

The list can then be converted back into a string.

```python
word = "".join(word)
```

Result:

```python
"zbc"
```

### String Versus List

| Feature | String | List |
|---|---|---|
| Supports indexing | Yes | Yes |
| Supports traversal | Yes | Yes |
| Mutable | No | Yes |
| Supports direct element swapping | No | Yes |
| Suitable for character modification | Requires reconstruction | Yes |

This distinction is important when applying array-based manipulation techniques to strings.

## Why `(c + 1) // 2` Is Required

The first occurrence index is zero-based.

Therefore:

```text
Prefix length = c + 1
```

Reversing a prefix requires swapping its first and last elements, followed by its second and second-last elements, until the center is reached.

The required number of swaps is:

```text
Prefix length // 2
```

Substituting the prefix length:

```text
(c + 1) // 2
```

| Prefix | Last Index | Length | Required Swaps |
|---|---:|---:|---:|
| a | 0 | 1 | 0 |
| ab | 1 | 2 | 1 |
| abc | 2 | 3 | 1 |
| abcd | 3 | 4 | 2 |
| abcde | 4 | 5 | 2 |
| abcdef | 5 | 6 | 3 |

For odd-length prefixes, the middle character remains in its original position.

For even-length prefixes, all characters are involved in the reversal.

## Why the First Occurrence Is Used

The search loop contains:

```python
if i == ch:
    break
```

The `break` statement terminates the loop immediately after encountering the first matching character.

For example:

```python
word = "abcdefd"
ch = "d"
```

The character appears at indices `3` and `6`.

However, only index `3` is used to define the prefix.

Without the early termination, the algorithm could incorrectly reverse a larger portion of the string.

---

## Correctness of the Algorithm

### Character Absence

If `ch` does not exist in `word`, the function returns the original string.

This satisfies the problem requirement directly.

### Identifying the Prefix

The counter `c` increases once for every character preceding the first occurrence of `ch`.

When the matching character is found, the search terminates.

Therefore, `c` correctly identifies the final index of the required prefix.

### Reversing the Prefix

Each iteration swaps two corresponding characters from opposite ends of the prefix.

The left pointer advances automatically through the `for` loop.

The right pointer decreases after every swap.

For a prefix of length `m`, exactly `m // 2` swaps are performed.

After these swaps, every character is placed in its required reversed position.

### Preserving the Suffix

The reversal pointers remain inside the original prefix boundaries.

Therefore, no character after the first occurrence of `ch` is modified.

### Termination

The character list is joined into a string and returned.

The resulting string contains the reversed prefix followed by the unchanged suffix.

Therefore, the algorithm is correct.

---

## Additional Dry Run — Odd-Length Prefix

### Input

```python
word = "abcde"
ch = "c"
```

First occurrence:

```python
c = 2
```

Number of swaps:

```text
(2 + 1) // 2 = 1
```

| `i` | `c` Before | Swap | Result | `c` After |
|---:|---:|---|---|---:|
| 0 | 2 | a and c | `cbade` | 1 |

Final output:

```python
"cbade"
```

The middle character `b` remains unchanged.

## Additional Dry Run — Character Not Found

### Input

```python
word = "abcd"
ch = "z"
```

Evaluate:

```text
'z' not in 'abcd'
True
```

Execute:

```python
return word
```

Final output:

```python
"abcd"
```

No list conversion, searching loop or swapping is performed.

## Additional Dry Run — Character at First Index

### Input

```python
word = "abcd"
ch = "a"
```

The search terminates immediately.

```python
c = 0
```

Number of swaps:

```text
(0 + 1) // 2 = 0
```

The reversal loop does not execute.

Final output:

```python
"abcd"
```

---

## Complexity Analysis

Let `n` represent the length of the string and `m` represent the length of the prefix.

### Time Complexity

The membership check:

```python
if ch not in word:
```

Requires O(n) time in the worst case.

Converting the string into a list:

```python
word = list(word)
```

Requires O(n) time.

Finding the first occurrence requires O(m) time.

Reversing the prefix requires:

```text
m // 2 swaps
```

Therefore, reversal requires O(m) time.

Joining the character list requires O(n) time.

| Operation | Complexity |
|---|---|
| Counter initialization | O(1) |
| Character membership checking | O(n) |
| String-to-list conversion | O(n) |
| Finding the first occurrence | O(m) |
| Prefix reversal | O(m) |
| List-to-string conversion | O(n) |

Combining all operations:

```text
T(n) = O(n) + O(n) + O(m) + O(m) + O(n)
```

Since `m <= n`:

```text
T(n) = O(n)
```

**Final Time Complexity: O(n)**

### Space Complexity

The solution creates a character list containing `n` elements.

```python
word = list(word)
```

This requires O(n) additional space.

The variables `c` and `i` require constant space.

The final string also requires storage for `n` characters.

```text
S(n) = O(n)
```

**Final Auxiliary Space Complexity: O(n)**

Unlike array reversal problems, this Python implementation cannot achieve constant auxiliary space because strings are immutable and a mutable character list is created.

### Best, Average and Worst Cases

| Case | Time Complexity | Auxiliary Space |
|---|---|---|
| Character absent | O(n) | O(1) |
| Character at first position | O(n) | O(n) |
| Character at middle position | O(n) | O(n) |
| Character at final position | O(n) | O(n) |

The worst-case complexity remains linear.

---

## Edge Cases

| Word | Character | Expected Output | Scenario |
|---|---|---|---|
| `"abcdefd"` | `"d"` | `"dcbaefd"` | Multiple occurrences |
| `"xyxzxe"` | `"z"` | `"zxyxxe"` | Repeated characters |
| `"abcd"` | `"z"` | `"abcd"` | Character absent |
| `"abcd"` | `"a"` | `"abcd"` | First position |
| `"abcd"` | `"d"` | `"dcba"` | Entire string reversed |
| `"abcd"` | `"b"` | `"bacd"` | Two-character prefix |
| `"abcd"` | `"c"` | `"cbad"` | Odd-length prefix |
| `"a"` | `"a"` | `"a"` | Single matching character |
| `"a"` | `"b"` | `"a"` | Single non-matching character |
| `"aaaa"` | `"a"` | `"aaaa"` | All characters identical |
| `"ababa"` | `"b"` | `"baaba"` | First occurrence only |
| `"abcdef"` | `"e"` | `"edcbaf"` | Longer odd-length prefix |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 113/113 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 19.26 MB |
| Memory Beats | 24.20% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(n) |
| Submission Date | December 21, 2026 |
| Submission Time | 10:22 PM |

## Performance Analysis

The submitted solution passed all 113 test cases.

The recorded runtime was 0 ms, beating 100% of submissions according to the displayed LeetCode measurement.

The memory usage was 19.26 MB, beating 24.20% of submissions.

The solution requires additional memory because the original string is converted into a list before performing swaps.

However, the overall time complexity remains linear.

The reported 0 ms runtime is a rounded execution measurement and does not mean that the algorithm performs no computational work.

Runtime and memory percentiles may vary between submissions.

---

## Comparison of Possible Approaches

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| List conversion and two-pointer swapping | O(n) | O(n) |
| String slicing and concatenation | O(n) | O(n) |
| Reversal using `reversed()` | O(n) | O(n) |
| Repeated string reconstruction | O(n²) worst case | O(n) peak space |

## Possible Simplification — String Slicing

Python provides slicing operations that can reverse a specific portion of a string.

For example:

```python
word[:c + 1][::-1] + word[c + 1:]
```

The first expression extracts and reverses the prefix.

The second expression preserves the remaining suffix.

Although this could simplify the implementation, both approaches have linear time and space complexity.

I retained the two-pointer implementation because it directly reinforces the reversal technique that I have been practicing.

The slicing-based alternative has not been submitted or benchmarked.

---

## Comparison With Previously Solved Problems

| Problem | Main Concept |
|---|---|
| #344 — Reverse String | Two-pointer character reversal |
| #557 — Reverse Words in a String III | Partial string reversal |
| #125 — Valid Palindrome | Character comparison |
| #75 — Sort Colors | Conditional pointer movement |
| #905 — Sort Array By Parity | In-place swapping |
| #977 — Squares of a Sorted Array | Opposite-direction two pointers |
| #167 — Two Sum II | Conditional endpoint movement |
| #2000 — Reverse Prefix of Word | Prefix identification and reversal |

## Connection With Reverse String

LeetCode 344 requires reversing an entire character array.

This problem requires reversing only a specific prefix.

Both problems use the same fundamental swapping operation.

```python
word[i], word[c] = word[c], word[i]
```

However, Reverse Prefix of Word first requires identifying the correct reversal boundary.

It also requires handling Python string immutability before applying the swapping technique.

---

## Concepts Used

### String Membership Checking

```python
if ch not in word:
```

Determines whether the required character exists.

### String Immutability

Understanding why individual characters cannot be modified directly.

### List Conversion

```python
word = list(word)
```

Creates a mutable sequence of characters.

### Index Tracking

```python
c += 1
```

Identifies the position of the first matching character.

### Early Termination

```python
break
```

Stops searching when the first occurrence is found.

### Two-Pointer Reversal

```python
word[i], word[c] = word[c], word[i]
```

Reverses characters by swapping corresponding positions.

### Integer Division

```python
(c + 1) // 2
```

Determines the exact number of required swaps.

### String Reconstruction

```python
"".join(word)
```

Converts the modified character list back into a string.

## Mistakes and Corrections Summary

| Mistake | Correction |
|---|---|
| Attempted to swap immutable string characters | Converted the string into a list |
| Used `c // 2` for the reversal loop | Used `(c + 1) // 2` |
| Treated the last index as the prefix length | Added one to obtain the actual length |
| Needed to return a string after list modification | Used `"".join(word)` |
| Could print the original string twice when the character was absent | Returned the original string immediately |

## Key Learnings

- Applying previously learned two-pointer techniques to strings.
- Understanding Python string immutability.
- Converting strings into mutable character lists.
- Identifying the first occurrence of a character.
- Using `break` for early loop termination.
- Distinguishing between an element index and a sequence length.
- Calculating the correct number of reversal swaps.
- Handling odd-length and even-length prefixes.
- Preserving portions of a string during partial reversal.
- Understanding how Python evaluates `range()` before loop execution.
- Reconstructing strings using `join()`.
- Analyzing the space requirements of string manipulation.
- Recognizing and correcting off-by-one errors.

## Personal Takeaway

I independently developed the initial approach of locating the first occurrence of the required character and reversing the prefix using two-pointer swapping.

My initial implementation encountered a runtime error because I attempted to modify individual characters of a Python string.

I correctly identified that strings are immutable and recognized the need to convert the string into a mutable list.

I requested assistance with implementing the conversion and correcting the reversal loop boundary.

The final implementation preserved my original searching logic, counter variable and swapping approach.

This problem helped reinforce the importance of understanding data type properties before applying an algorithm. A technique that works directly on a list may require additional handling when applied to a string.

It also demonstrated how a small indexing mistake can affect the correctness of an otherwise valid approach.

The initial algorithmic approach was independently developed, while the final implementation required assistance with string conversion and boundary correction.

## Conclusion

I completed Reverse Prefix of Word using list conversion and two-pointer reversal.

The algorithm identifies the first occurrence of the required character, reverses the corresponding prefix and preserves the remaining suffix.

- **Time Complexity:** O(n)
- **Auxiliary Space Complexity:** O(n)
- **Test Cases Passed:** 113/113
- **Runtime:** 0 ms
- **Memory Usage:** 19.26 MB
- **Submission Status:** Accepted

This problem strengthened my understanding of string manipulation, immutability, two-pointer reversal, index-based reasoning and boundary handling.