# 1207. Unique Number of Occurrences

## Problem Information

| Property | Details |
|---|---|
| Problem Number | 1207 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Hash Table, Sets, Frequency Counting |
| Status | Accepted |
| Date Solved | December 13, 2026 |

[LeetCode Problem](https://leetcode.com/problems/unique-number-of-occurrences/)

## Problem Statement

Given an integer array `arr`, return `True` if the number of occurrences of each distinct element is unique. Otherwise, return `False`.

## Examples

### Example 1

```python
Input: arr = [1,2,2,1,1,3]
Output: True
```

The frequencies of the elements are 3, 2, and 1. Since every frequency is different, the result is `True`.

### Example 2

```python
Input: arr = [1,2]
Output: False
```

Both elements occur once, so their frequencies are not unique.

### Example 3

```python
Input: arr = [-3,0,1,-3,1,1,1,-3,10,0]
Output: True
```

The frequencies are 3, 2, 4, and 1. All frequencies are unique.

## Constraints

- `1 <= arr.length <= 1000`
- `-1000 <= arr[i] <= 1000`

## Approach — Dictionary and Set

My approach was to count the occurrences of every distinct element using a dictionary.

After constructing the frequency dictionary, I observed that converting its values into a set would remove duplicate frequencies.

If the number of original frequencies equals the number of distinct frequencies, every element has a unique occurrence count.

This allows me to determine the result without performing nested comparisons.

## Local Implementation

```python
arr = [-3,0,1,-3,1,1,1,-3,10,0]
freq = {}

for i in arr:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

if len(freq.values()) == len(set(freq.values())):
    print(True)
else:
    print(False)
```

Output:

```text
True
```

## Algorithm

1. Initialize an empty dictionary named `freq`.
2. Traverse every element of the array.
3. If the element already exists in the dictionary, increment its frequency.
4. Otherwise, insert the element with an initial frequency of one.
5. Retrieve the frequency values using `freq.values()`.
6. Convert those values into a set to remove duplicate frequencies.
7. Compare the number of original frequencies with the size of the set.
8. Return `True` if both sizes are equal. Otherwise, return `False`.

## Final Accepted Solution

```python
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        freq = {}
        for i in arr:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        if len(freq.values()) == len(set(freq.values())):
            return True
        else:
            return False
```

## Dry Run

### Input

```python
arr = [1,2,2,1,1,3]
```

### Phase 1 — Frequency Counting

| Iteration | Element | Operation | Dictionary |
|---|---:|---|---|
| Initial | — | Initialize | `{}` |
| 1 | 1 | Insert | `{1:1}` |
| 2 | 2 | Insert | `{1:1,2:1}` |
| 3 | 2 | Increment | `{1:1,2:2}` |
| 4 | 1 | Increment | `{1:2,2:2}` |
| 5 | 1 | Increment | `{1:3,2:2}` |
| 6 | 3 | Insert | `{1:3,2:2,3:1}` |

Final dictionary:

```python
freq = {1: 3, 2: 2, 3: 1}
```

### Phase 2 — Retrieve Frequencies

```python
freq.values()
```

Result:

```text
dict_values([3, 2, 1])
```

Number of frequencies:

```text
3
```

### Phase 3 — Remove Duplicate Frequencies

```python
set(freq.values())
```

Result:

```python
{1, 2, 3}
```

Number of distinct frequencies:

```text
3
```

### Phase 4 — Comparison

```python
len(freq.values()) == len(set(freq.values()))
```

```text
3 == 3
```

### Final Output

```text
True
```

## Dry Run — Duplicate Frequencies

### Input

```python
arr = [1,1,2,2]
```

Frequency dictionary:

```python
freq = {1: 2, 2: 2}
```

Dictionary values:

```text
[2, 2]
```

After converting the values into a set:

```python
{2}
```

Comparison:

```text
2 == 1
```

### Output

```text
False
```

The set contains fewer elements because both distinct integers have the same frequency.

## Why the Algorithm Works

A dictionary stores one frequency for every distinct element.

A set stores only distinct values and automatically removes duplicates.

Therefore, if any two elements have the same frequency, converting the dictionary values into a set reduces the number of stored frequencies.

If the sizes remain equal, no duplicate frequencies exist.

Comparing these two sizes is sufficient to determine whether all occurrence counts are unique.

## Complexity Analysis

Let:

- `n` represent the number of elements in the array.
- `k` represent the number of distinct elements.

### Time Complexity: O(n) Average Case

| Operation | Complexity |
|---|---|
| Initialize dictionary | O(1) |
| Traverse input array | O(n) |
| Dictionary membership checking | O(1) average |
| Insert or update frequency | O(1) average |
| Retrieve dictionary values view | O(1) |
| Construct frequency set | O(k) average |
| Compare lengths | O(1) |

Overall average time complexity:

```text
O(n + k)
```

Since `k <= n`:

```text
O(n + n)
= O(2n)
= O(n)
```

### Auxiliary Space Complexity: O(n)

The dictionary stores `k` distinct elements and their corresponding frequencies.

The set stores at most `k` distinct frequency values.

Therefore:

```text
O(k + k)
= O(k)
```

In the general worst case, `k = n`.

Thus, the auxiliary space complexity is bounded by:

```text
O(n)
```

## Test Cases

| Input | Expected Output |
|---|---|
| `[1,2,2,1,1,3]` | True |
| `[1,2]` | False |
| `[-3,0,1,-3,1,1,1,-3,10,0]` | True |
| `[5,5,5]` | True |
| `[1,1,2,2]` | False |
| `[1]` | True |
| `[1,2,3,4]` | False |
| `[0,0,-1]` | True |
| `[-1,-1,0,0]` | False |
| `[1,2,2,3,3,3]` | True |

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 73/73 |
| Runtime | 0 ms |
| Runtime Percentile | Beats 100.00% |
| Memory Usage | 19.35 MB |
| Memory Percentile | Beats 13.36% |
| Language | Python3 |
| Submission Date | December 13, 2026 |
| Submission Time | 1:34 PM |

## Key Learnings

- Implementing dictionary-based frequency counting.
- Checking and updating dictionary keys.
- Accessing dictionary values using `values()`.
- Using sets to eliminate duplicate values.
- Combining dictionaries and sets within a single algorithm.
- Comparing collection lengths to detect duplicate occurrences.
- Analyzing the complexity of multiple data structures.
- Avoiding unnecessary nested loops.
- Applying previously learned concepts to unfamiliar problems.

## Conclusion

I solved this problem by combining dictionary-based frequency counting with set-based duplicate detection.

This problem helped me reinforce my understanding of dictionaries and demonstrate how different data structures can work together to simplify an algorithm.

The final solution achieved O(n) average time complexity and O(n) general auxiliary space complexity, successfully passing all 73 LeetCode test cases with a reported runtime of 0 ms.