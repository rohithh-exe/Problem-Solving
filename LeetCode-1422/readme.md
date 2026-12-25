# LeetCode 1422 — Maximum Score After Splitting a String

## Problem Information

| Information | Details |
|---|---|
| Problem Number | 1422 |
| Problem Name | Maximum Score After Splitting a String |
| Difficulty | Easy |
| Language | Python |
| Topic | String |
| Pattern | Prefix Sum / Running Count |
| Status | Accepted |
| Date Solved | December 24, 2026 |

**Problem Link:** [Maximum Score After Splitting a String](https://leetcode.com/problems/maximum-score-after-splitting-a-string/)

---

## Problem Statement

Given a binary string `s`, split it into two non-empty substrings such that the score is maximum.

The score is calculated by adding the number of zeros in the left substring and the number of ones in the right substring.

Return the maximum possible score.

## Examples

### Example 1

```text
Input: s = "011101"
Output: 5
```

| Left Substring | Right Substring | Score |
|---|---|---:|
| "0" | "11101" | 5 |
| "01" | "1101" | 4 |
| "011" | "101" | 3 |
| "0111" | "01" | 2 |
| "01110" | "1" | 3 |

The maximum possible score is `5`.

### Example 2

```text
Input: s = "00111"
Output: 5
```

```text
Left  = "00"  → 2 zeros
Right = "111" → 3 ones

Score = 2 + 3 = 5
```

### Example 3

```text
Input: s = "1111"
Output: 3
```

## Constraints

- `2 <= s.length <= 500`
- The string contains only `0` and `1`.

---

## My Initial Approach

Initially, I tried applying the running sum concept that I had practised in previous problems.

My idea was to maintain two variables representing the left and right sides of the string and calculate the maximum score during traversal.

However, I misunderstood how the score should be calculated.

### Original Implementation

```python
s = "00111"
right = len(s)
left = 0
score = 0
cur = 0
maximum = 0
for i in range(len(s)):
    right -= 1
    score = cur
    cur = right + left
    maximum = max(cur,score)
    left += 1
print(maximum)
```

### Result

```text
Input: "00111"

Expected Output: 5
Actual Output:   4
```

### Problems With My Initial Implementation

- I initialized `right` with the length of the string instead of the number of ones.
- I increased `left` regardless of the current character.
- I decreased `right` regardless of the current character.
- I compared only the current and previous scores instead of maintaining the overall maximum.
- I allowed the right substring to become empty.

My approach was counting the length of both substrings instead of counting the required characters.

---

## Development of My Solution

### Step 1 — Counting the Ones

After understanding the scoring condition, I identified that Python's `count()` function could be used to calculate the initial number of ones.

```python
right = s.count("1")
left = 0
```

### Step 2 — Updating the Counts

When a zero moves to the left substring, the left score increases.

When a one moves from the right substring to the left substring, the right score decreases.

```python
if s[i] == "0":
    left += 1
else:
    right -= 1
```

### Step 3 — Maintaining the Maximum Score

The current score is calculated by adding `left` and `right`.

The maximum score is updated by comparing it with the current score.

```python
maximum = max(maximum, right + left)
```

### Step 4 — Maintaining Non-Empty Substrings

Both substrings must contain at least one character.

Therefore, the loop should not include the last character.

```python
for i in range(len(s) - 1):
```

### Intermediate Implementation

```python
s = "00111"
right = s.count("1")
left = 0
maximum = 0
for i in range(len(s)-1):
    if s[i] == 0:
        left += 1
    else:
        right -= 1
    maximum = max(maximum,right + left)
print(maximum)
```

### Mistake in This Implementation

I compared a string character with an integer.

```python
# Incorrect
if s[i] == 0:

# Correct
if s[i] == "0":
```

Since `s[i]` is a string character, comparing it with the integer `0` always resulted in a false condition.

After receiving a hint to check the condition, I corrected this mistake.

---

## Final Approach — Running Count

The final approach maintains the number of zeros in the left substring and the number of ones in the right substring.

Initially, all the ones are counted using the `count()` function.

During each iteration, the corresponding count is updated based on the current character, and the maximum score is calculated.

This avoids repeatedly counting the characters in both substrings for every possible split.

### Final Python Solution

```python
class Solution:
    def maxScore(self, s: str) -> int:
        right = s.count("1")
        left = 0
        maximum = 0

        for i in range(len(s) - 1):
            if s[i] == "0":
                left += 1
            else:
                right -= 1

            maximum = max(maximum, right + left)

        return maximum
```

### Variables Used

| Variable | Purpose |
|---|---|
| `s` | Input binary string |
| `right` | Number of ones in the right substring |
| `left` | Number of zeros in the left substring |
| `maximum` | Highest score found so far |
| `i` | Current character index |

---

## Algorithm

1. Count the total number of ones in the string.
2. Initialize `left` and `maximum` as zero.
3. Traverse the string until the second-last character.
4. If the current character is zero, increase `left`.
5. Otherwise, decrease `right`.
6. Calculate the current score by adding both counts.
7. Update the maximum score.
8. Return `maximum` after checking all valid splits.

---

## Dry Run

### Input

```python
s = "00111"
```

### Initial Values

```text
right   = 3
left    = 0
maximum = 0
```

### Iteration Table

| Index | Character | Left Zeros | Right Ones | Current Score | Maximum |
|---:|---|---:|---:|---:|---:|
| 0 | "0" | 1 | 3 | 4 | 4 |
| 1 | "0" | 2 | 3 | 5 | 5 |
| 2 | "1" | 2 | 2 | 4 | 5 |
| 3 | "1" | 2 | 1 | 3 | 5 |

### Split Representation

```text
Original String: 0 0 1 1 1

Split 1: 0       | 0 1 1 1  → Score = 4
Split 2: 0 0     | 1 1 1    → Score = 5
Split 3: 0 0 1   | 1 1      → Score = 4
Split 4: 0 0 1 1 | 1        → Score = 3
```

The maximum score is obtained when the string is split into `"00"` and `"111"`.

### Final Output

```text
5
```

---

## Why This Solution Works

Initially, `right` contains the total number of ones in the string, while `left` is zero.

During each iteration, one character moves from the right substring to the left substring.

- If the character is zero, it contributes to the left score.
- If the character is one, it no longer contributes to the right score.

After updating the counts, `left + right` represents the exact score for the current split.

Since every valid split is considered and the highest score is maintained, the function returns the maximum possible score.

The final character is excluded from traversal to ensure that the right substring is never empty.

---

## Complexity Analysis

### Time Complexity — O(n)

- Counting the number of ones takes O(n).
- Traversing the string takes O(n).
- Updating the counts and maximum takes O(1) per iteration.

```text
O(n) + O(n) = O(n)
```

**Overall Time Complexity: O(n)**

### Space Complexity — O(1)

Only a constant number of variables are used.

No additional arrays or substrings are created.

**Overall Auxiliary Space Complexity: O(1)**

---

## Approach Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Brute Force Using String Slicing | O(n²) | O(n) |
| Prefix and Suffix Count Arrays | O(n) | O(n) |
| Running Count — Final Approach | O(n) | O(1) |

The running count approach avoids repeatedly counting zeros and ones and does not require additional arrays.

The first two approaches are included for theoretical comparison.

---

## Edge Cases

| Input | Expected Output | Reason |
|---|---:|---|
| `"00"` | 1 | Minimum length with only zeros |
| `"11"` | 1 | Minimum length with only ones |
| `"01"` | 2 | Both characters contribute |
| `"10"` | 0 | Neither character contributes |
| `"0000"` | 3 | All zeros |
| `"1111"` | 3 | All ones |
| `"0101"` | 3 | Alternating characters |
| `"00111"` | 5 | All zeros followed by ones |
| `"011101"` | 5 | Multiple possible splits |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 104/104 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 19.14 MB |
| Memory Beats | 53.42% |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| Submitted On | December 24, 2026 |

---

## Mistakes I Made

| Mistake | Correction |
|---|---|
| Initialized `right` using string length | Used `s.count("1")` |
| Increased the left count for every character | Increased it only for zeros |
| Decreased the right count for every character | Decreased it only for ones |
| Compared current and previous scores | Maintained the overall maximum |
| Traversed the entire string | Excluded the last character |
| Compared a string with an integer | Used `"0"` instead of `0` |

## Concepts Practised

- String traversal
- Running count
- Prefix and suffix concepts
- Maximum value tracking
- Conditional statements
- Python `count()` function
- Character comparison
- Loop boundaries
- Edge case handling
- Constant space optimization

## Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| 1480. Running Sum of 1D Array | Easy | Running Sum |
| 1732. Find the Highest Altitude | Easy | Maximum Tracking |
| 724. Find Pivot Index | Easy | Left and Right Sum |
| 1991. Find the Middle Index in Array | Easy | Running Sum |
| 1413. Minimum Value to Get Positive Step by Step Sum | Easy | Minimum Tracking |
| 2574. Left and Right Sum Differences | Easy | Prefix and Suffix Sum |
| 303. Range Sum Query - Immutable | Easy | Prefix Sum |

---

## Problem-Solving Attribution

| Contribution | Attribution |
|---|---|
| Initial Approach | Independent attempt |
| Maintaining Left and Right Variables | Independently identified |
| Identifying the Correct Scoring Logic | Guided |
| Using the `count()` Function | Independently identified after guidance |
| Updating the Left Count | Independently identified after guidance |
| Updating the Right Count | Guided |
| Maximum Score Calculation | Guided |
| Loop Boundary | Guided |
| Correcting the Character Comparison | Independently corrected after a hint |
| Final Implementation | Written using guided logic |

I initially attempted to solve the problem independently using the running sum pattern.

However, I struggled to understand how the left and right counts should be updated based on the scoring condition.

I required step-by-step guidance to develop the correct approach. After understanding the individual steps, I combined them and implemented the solution.

**Final Attribution:** Guided approach and implementation.

**Independent Reattempt:** Pending.

---

## My Problem-Solving Experience

I struggled to concentrate while solving this problem and was unable to develop the correct approach independently.

Although I had already practised several running sum problems, I found it difficult to apply the same concept to a string-based problem.

After breaking the problem into smaller steps, I understood how the left and right counts should be maintained.

I also understood why the last character should not be included in the loop and why the maximum score must be maintained throughout the traversal.

## Key Learnings

- Running sum concepts can also be applied to character counting.
- Understanding the scoring condition is important before writing code.
- String characters and integers are different data types in Python.
- Maintaining a maximum value requires comparing the current result with the previous maximum.
- Loop boundaries must follow the conditions given in the problem.
- Repeated calculations can be avoided by maintaining counts during traversal.

## Personal Takeaway

I need to improve my focus and ability to understand the problem completely before starting the implementation.

Although I understood the running count approach after receiving guidance, I still need to practise applying previously learned patterns in different situations without depending on hints.

I should reattempt this problem independently to verify my understanding.

## Conclusion

I successfully completed the Maximum Score After Splitting a String problem using the running count approach with O(n) time complexity and O(1) auxiliary space complexity.

This problem helped me understand how prefix and suffix concepts can be applied to strings while maintaining constant auxiliary space.