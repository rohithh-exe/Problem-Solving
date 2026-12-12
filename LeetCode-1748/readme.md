# 1748. Sum of Unique Elements

## Problem Information

| Property | Details |
|---|---|
| Problem Number | 1748 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Hash Table, Frequency Counting |
| Status | Accepted |
| Date Solved | December 13, 2026 |

[LeetCode Problem](https://leetcode.com/problems/sum-of-unique-elements/)

## Problem Statement

Given an integer array `nums`, return the sum of all elements that appear exactly once in the array.

## Examples

### Example 1

```python
Input: nums = [1,2,3,2]
Output: 4
```

The unique elements are 1 and 3. Their sum is 4.

### Example 2

```python
Input: nums = [1,1,1,1,1]
Output: 0
```

Every element is repeated, so there are no unique elements.

### Example 3

```python
Input: nums = [1,2,3,4,5]
Output: 15
```

Every element appears exactly once.

## Constraints

- `1 <= nums.length <= 100`
- `1 <= nums[i] <= 100`

## Approach — Dictionary-Based Frequency Counting

My initial idea was to create a dictionary containing the frequencies of all elements in the array.

After calculating the frequencies, I would traverse the dictionary and add the keys whose corresponding frequency is exactly one.

This approach avoids repeatedly searching the original array to determine whether an element is unique.

## Understanding Dictionary Operations

While implementing the algorithm, I focused on understanding the syntax and operations of Python dictionaries.

### Creating an Empty Dictionary

```python
freq = {}
```

### Inserting a Key-Value Pair

```python
freq[5] = 1
```

### Updating an Existing Frequency

```python
freq[5] += 1
```

### Checking Whether a Key Exists

```python
if i in freq:
    freq[i] += 1
else:
    freq[i] = 1
```

### Accessing an Individual Frequency

I initially considered using the `values()` method to identify elements with a frequency of one.

However, `freq.values()` returns all the values stored in the dictionary rather than the value associated with a specific key.

The correct operation is:

```python
if freq[i] == 1:
    total += i
```

This accesses the frequency of the current key and adds the key itself to the total.

## Local Implementation

```python
nums = [1,2,3,2]
freq = {}

for i in nums:
    if i in freq:
        freq[i] += 1
    else:
        freq[i] = 1

total = 0

for i in freq:
    if freq[i] == 1:
        total += i

print(total)
```

Output:

```text
4
```

## Algorithm

1. Initialize an empty dictionary named `freq`.
2. Traverse the input array.
3. If the current element exists in the dictionary, increment its frequency.
4. Otherwise, insert the element with an initial frequency of one.
5. Initialize `total = 0`.
6. Traverse the keys of the dictionary.
7. If a key has a frequency of one, add that key to `total`.
8. Return the final total.

## Final Accepted Solution

```python
class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        freq = {}
        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        total = 0
        for i in freq:
            if freq[i] == 1:
                total += i
        return total
```

## Dry Run

### Input

```python
nums = [1,2,3,2]
```

### Phase 1 — Frequency Counting

| Iteration | Element | Operation | Dictionary |
|---|---:|---|---|
| Initial | — | Initialize | `{}` |
| 1 | 1 | Insert key | `{1:1}` |
| 2 | 2 | Insert key | `{1:1,2:1}` |
| 3 | 3 | Insert key | `{1:1,2:1,3:1}` |
| 4 | 2 | Increment frequency | `{1:1,2:2,3:1}` |

Final dictionary:

```python
freq = {1: 1, 2: 2, 3: 1}
```

### Phase 2 — Calculate the Sum

| Key | Frequency | Operation | Total |
|---:|---:|---|---:|
| 1 | 1 | Add 1 | 1 |
| 2 | 2 | Skip | 1 |
| 3 | 1 | Add 3 | 4 |

### Final Output

```text
4
```

## Why the Algorithm Works

After the first traversal, the dictionary contains the exact occurrence count of every distinct element in the input array.

During the second traversal, only keys with a frequency of one are added to the total.

Repeated elements are excluded, and each unique element is added exactly once.

Therefore, the returned total is the sum of all unique elements.

## Complexity Analysis

### Time Complexity: O(n) Average Case

Let:

- `n` represent the number of elements in the input array.
- `k` represent the number of distinct elements.

| Operation | Complexity |
|---|---|
| Initialize dictionary | O(1) |
| Traverse input array | O(n) |
| Dictionary membership check | O(1) average |
| Insert or update frequency | O(1) average |
| Traverse dictionary | O(k) |
| Return total | O(1) |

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

The two loops execute sequentially rather than being nested. Therefore, their complexities are added, not multiplied.

### Auxiliary Space Complexity: O(n)

The dictionary stores one key-value pair for every distinct element.

In the general worst case, all elements may be distinct.

```text
O(k) <= O(n)
```

Therefore, the general auxiliary space complexity is O(n).

Under this problem's fixed value range of 1–100, the dictionary can contain at most 100 keys, making its auxiliary space bounded by a constant.

## Test Cases

| Input | Expected Output |
|---|---:|
| `[1,2,3,2]` | 4 |
| `[1,1,1,1,1]` | 0 |
| `[1,2,3,4,5]` | 15 |
| `[5]` | 5 |
| `[2,2,3,3,7]` | 7 |
| `[4,5,4,6,5,7]` | 13 |
| `[100,1,100]` | 1 |
| `[1,1,2,2,3,3]` | 0 |
| `[100]` | 100 |

## LeetCode Submission Results

| Metric | Result |
|---|---|
| Status | Accepted |
| Test Cases Passed | 73/73 |
| Runtime | 0 ms |
| Runtime Percentile | Beats 100.00% |
| Memory Usage | 19.22 MB |
| Memory Percentile | Beats 27.66% |
| Language | Python3 |
| Submission Date | December 13, 2026 |

## Key Learnings

- Creating and manipulating Python dictionaries.
- Using key-value pairs for frequency counting.
- Checking whether a key exists before updating its frequency.
- Understanding the difference between dictionary keys and values.
- Accessing individual values using dictionary indexing.
- Identifying unique elements through frequency counting.
- Understanding the complexity of sequential loops.
- Accounting for additional dictionary memory in space complexity.
- Implementing frequency counting without relying on the Counter function.

## Conclusion

I solved this problem using a dictionary to store element frequencies and a second traversal to calculate the sum of unique elements.

This approach helped me strengthen my understanding of dictionary syntax and frequency-based problem solving.

The final solution achieved O(n) average time complexity and O(n) general auxiliary space complexity, successfully passing all 73 LeetCode test cases with a reported runtime of 0 ms.