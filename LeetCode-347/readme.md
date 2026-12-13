# LeetCode 347 — Top K Frequent Elements

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 347 |
| Difficulty | Medium |
| Language | Python |
| Topics | Arrays, Hashing, Sorting, Bucket Sort |
| Status | Accepted |
| Date Solved | December 13, 2026 |
| Problem Link | [Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) |

## Problem Statement

Given an integer array `nums` and an integer `k`, return the `k` most frequently occurring elements. The elements can be returned in any order.

## Examples

### Example 1

```python
Input: nums = [1,1,1,2,2,3], k = 2
Output: [1,2]
```

### Example 2

```python
Input: nums = [1], k = 1
Output: [1]
```

### Example 3

```python
Input: nums = [9,9,9,9,8,8,8,7], k = 2
Output: [9,8]
```

## Constraints

- `1 <= nums.length <= 10^5`
- `-10^4 <= nums[i] <= 10^4`
- `k` is between 1 and the number of unique elements.
- The answer is guaranteed to be unique.
- The required algorithm must have better than `O(n log n)` time complexity.

---

## Approach 1 — Dictionary and Sorting

### Initial Thought Process

Since I had already solved problems involving frequency counting using dictionaries, I decided to apply the same concept to this problem.

My initial idea was to count the occurrences of each element, sort the elements according to their frequencies and extract the first `k` elements.

I faced some difficulties while sorting dictionary elements based on their values. After referring to Python sorting syntax, I learned how to use a lambda function with the `sorted()` method.

### Algorithm

1. Initialize an empty dictionary to store frequencies.
2. Traverse the array and count the occurrences of every element.
3. Convert the dictionary entries into key-value tuples using `items()`.
4. Sort the tuples based on their frequencies in descending order.
5. Extract the first `k` keys.
6. Return the resulting list.

### Python Solution

```python
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        result = []
        output = []

        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        result = sorted(freq.items(), key=lambda kv: kv[1], reverse=True)

        for i in range(k):
            output.append(result[i][0])

        return output
```

### Dry Run

```python
nums = [1,1,1,2,2,3]
k = 2
```

**Step 1 — Frequency counting**

| Element | Frequency |
|---|---:|
| 1 | 3 |
| 2 | 2 |
| 3 | 1 |

```python
freq = {1: 3, 2: 2, 3: 1}
```

**Step 2 — Convert dictionary into tuples**

```python
[(1, 3), (2, 2), (3, 1)]
```

**Step 3 — Sort based on frequency**

```python
result = [(1, 3), (2, 2), (3, 1)]
```

**Step 4 — Extract the first k elements**

| Iteration | Selected element | Output |
|---|---:|---|
| 0 | 1 | `[1]` |
| 1 | 2 | `[1,2]` |

```python
Output: [1,2]
```

### Understanding Lambda Sorting

```python
sorted(freq.items(), key=lambda kv: kv[1], reverse=True)
```

Each dictionary item is represented as a tuple containing the element and its frequency.

- `kv[0]` represents the element.
- `kv[1]` represents its frequency.
- `key=lambda kv: kv[1]` sorts based on frequency.
- `reverse=True` sorts in descending order.

### Mistakes and Corrections

Initially, I attempted to sort the dictionary directly.

```python
result = sorted(freq)
```

This sorted the dictionary keys instead of their frequencies.

My next attempt was:

```python
result = sorted(freq.values(), reverse=True)
```

This sorted the frequencies correctly but lost the corresponding elements.

I then tried:

```python
result = sorted(freq.items(), reverse=True)
```

However, Python sorts tuples based on their first element by default.

I corrected this by explicitly specifying the second element of each tuple as the sorting key.

```python
result = sorted(freq.items(), key=lambda kv: kv[1], reverse=True)
```

### Complexity Analysis

Let:

- `n` be the number of elements.
- `m` be the number of distinct elements.
- `k` be the number of required frequent elements.

| Operation | Time Complexity |
|---|---|
| Frequency counting | O(n) |
| Sorting dictionary items | O(m log m) |
| Extracting k elements | O(k) |

**Total Time Complexity**

```
O(n + m log m + k)
```

In the worst case, the number of distinct elements is equal to the array length.

```
Time Complexity: O(n log n)
```

**Space Complexity**

The dictionary, sorted list and output require additional space.

```
O(m + k) = O(n)
```

### Submission Performance

| Metric | Result |
|---|---|
| Status | Accepted |
| Runtime | 4 ms |
| Time Complexity | O(n log n) |
| Space Complexity | O(n) |

Although this approach was accepted and performed well, its worst-case time complexity does not satisfy the requested complexity improvement.

---

## Approach 2 — Bucket Sort

### Thought Process

To improve the time complexity, I explored how the most frequent elements could be identified without sorting the entire dictionary.

My initial optimization idea was to repeatedly find the maximum frequency. However, this would require repeated dictionary traversal and could result in `O(n²)` time complexity.

While learning the bucket-based approach through guidance, I understood that the maximum possible frequency of any element is limited by the length of the input array.

Instead of sorting the elements, I could group them into separate lists according to their frequencies.

The index of each bucket represents the frequency, and the bucket contains all elements having that frequency.

### Algorithm

1. Count the frequency of each element using a dictionary.
2. Create `n + 1` empty buckets.
3. Traverse the dictionary and store each element in the bucket corresponding to its frequency.
4. Traverse the buckets from the highest frequency to the lowest.
5. Append each element to the result list.
6. Return the result when exactly `k` elements have been collected.

### Python Solution

```python
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        result = []
        bucket = []

        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        for i in range(len(nums) + 1):
            bucket.append([])

        for key, value in freq.items():
            bucket[value].append(key)

        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                result.append(num)
                if len(result) == k:
                    return result
```

### Visual Representation

```text
Input: [1, 1, 1, 2, 2, 3]

             Frequency Counting
                     |
                     v
          {1: 3, 2: 2, 3: 1}
                     |
                     v
              Bucket Creation

Index     0     1     2     3     4     5     6
        +-----+-----+-----+-----+-----+-----+-----+
Bucket  | []  | [3] | [2] | [1] | []  | []  | []  |
        +-----+-----+-----+-----+-----+-----+-----+
           <---------------------------------
                  Backward Traversal

                     |
                     v
              Select k elements
                     |
                     v
                Output: [1,2]
```

### Dry Run

```python
nums = [1,1,1,2,2,3]
k = 2
```

**Step 1 — Count frequencies**

```python
freq = {1: 3, 2: 2, 3: 1}
```

**Step 2 — Create n + 1 empty buckets**

```python
bucket = [[], [], [], [], [], [], []]
```

**Step 3 — Populate the buckets**

| Element | Frequency | Operation |
|---|---:|---|
| 1 | 3 | `bucket[3].append(1)` |
| 2 | 2 | `bucket[2].append(2)` |
| 3 | 1 | `bucket[1].append(3)` |

```python
bucket = [[], [3], [2], [1], [], [], []]
```

**Step 4 — Traverse backwards**

| Index | Bucket | Result |
|---:|---|---|
| 6 | `[]` | `[]` |
| 5 | `[]` | `[]` |
| 4 | `[]` | `[]` |
| 3 | `[1]` | `[1]` |
| 2 | `[2]` | `[1,2]` |

Since the result contains exactly `k` elements, the function returns immediately.

```python
Output: [1,2]
```

## Mistakes Faced During Optimization

### 1. Repeated Maximum Frequency Search

My initial optimization idea was to repeatedly find the maximum frequency.

However, searching the dictionary `k` times would result in:

```
O(n × k)
```

In the worst case, this becomes `O(n²)`.

### 2. Incorrect Bucket Assignment

I initially attempted:

```python
bucket[4] = 9
```

This replaces the entire inner list with an integer.

The correct operation is:

```python
bucket[4].append(9)
```

This also allows multiple elements with the same frequency to be stored together.

### 3. Missing Bucket Population

After creating the empty buckets, I initially forgot to populate them before traversing them.

This resulted in an empty output.

```python
for key, value in freq.items():
    bucket[value].append(key)
```

Adding this step connected the frequency dictionary with the bucket structure.

### 4. Incorrect Loop Termination

I initially used `break` after collecting `k` elements.

```python
if len(result) == k:
    break
```

This only terminates the inner loop, allowing the outer loop to continue.

Using `return` terminates the entire function.

```python
if len(result) == k:
    return result
```

### 5. Overwriting the Parameter k

While converting my implementation into the LeetCode function, I wrote:

```python
for k, v in freq.items():
    bucket[v].append(k)
```

This overwrote the original value of `k`, causing incorrect results.

I corrected it by using separate variable names.

```python
for key, value in freq.items():
    bucket[value].append(key)
```

I also used different variable names for the nested loops to make the implementation clearer.

## Complexity Analysis — Bucket Sort

| Operation | Time Complexity |
|---|---|
| Frequency counting | O(n) |
| Bucket initialization | O(n) |
| Bucket population | O(m) |
| Backward traversal | O(n + k) |

Since `m <= n` and `k <= n`:

```
Time Complexity: O(n)
```

### Why the Nested Loops Are Not O(n²)

Although the retrieval process contains nested loops, each distinct element is stored in exactly one bucket.

The outer loop traverses the bucket indices, while the inner loop visits each selected element only once.

Therefore, the total number of operations is linear rather than quadratic.

### Space Complexity

Additional space is required for:

- The frequency dictionary.
- The `n + 1` buckets.
- The result list.

```
O(m + n + k) = O(n)
```

## Correctness

Every distinct element is placed in exactly one bucket based on its frequency.

By traversing the buckets in descending order, elements with higher frequencies are encountered before elements with lower frequencies.

Stopping immediately after collecting `k` elements ensures that the result contains exactly the required number of most frequent elements.

## Test Cases

| Input | k | Expected Output |
|---|---:|---|
| `[1,1,1,2,2,3]` | 2 | `[1,2]` |
| `[1]` | 1 | `[1]` |
| `[9,9,9,9,8,8,8,7]` | 2 | `[9,8]` |
| `[3,3,3,2,2,1]` | 2 | `[3,2]` |
| `[4,4,4,4]` | 1 | `[4]` |
| `[-1,-1,-2,-2,-2,3]` | 2 | `[-2,-1]` |
| `[5,5,3,3,1]` | 2 | `[5,3]` |
| `[1,2,3,4]` | 4 | `[1,2,3,4]` |

The order of the returned elements may vary.

## Submission Results — Optimized Solution

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 26/26 |
| Runtime | 13 ms |
| Runtime Beats | 13.23% |
| Memory Usage | 24.54 MB |
| Memory Beats | 20.44% |
| Language | Python 3 |
| Submission Date | December 13, 2026 |
| Submission Time | 8:41 PM |

## Comparison of Approaches

| Feature | Dictionary + Sorting | Bucket Sort |
|---|---|---|
| Time Complexity | O(n log n) | O(n) |
| Space Complexity | O(n) | O(n) |
| Submission Runtime | 4 ms | 13 ms |
| Implementation | Simpler | More complex |
| Sorting Required | Yes | No |
| Meets Required Time Complexity | No | Yes |

### Theoretical Complexity vs Practical Performance

An interesting observation was that my original sorting-based solution achieved a runtime of 4 ms, while the theoretically better bucket-based solution took 13 ms.

Python's built-in sorting function is highly optimized, whereas the bucket approach requires creating multiple empty lists and performing additional Python-level operations.

This helped me understand that better asymptotic complexity does not necessarily guarantee a lower execution time for every input. Actual performance also depends on implementation overhead, input characteristics and execution conditions.

## Key Learnings

- Applying dictionary-based frequency counting to Medium-level problems.
- Sorting dictionary items using lambda functions.
- Understanding the relationship between dictionary keys and values.
- Creating and manipulating nested lists.
- Grouping elements according to their frequencies.
- Implementing a bucket-based sorting approach.
- Traversing arrays in reverse order.
- Understanding the difference between `break` and `return`.
- Avoiding accidental variable overwriting.
- Analyzing nested loops based on their total iterations.
- Understanding the difference between theoretical complexity and practical runtime.

## Personal Takeaway

This was my first Medium-level LeetCode problem.

I was able to develop the initial frequency-counting and sorting approach using concepts from previously solved Easy problems, with reference material for dictionary sorting syntax.

The optimized approach was more challenging because bucket sort was a new concept for me. I needed guidance to understand bucket creation, frequency-based grouping and backward traversal.

Although the optimized solution had a higher measured runtime, it helped me understand how an algorithm can achieve linear time by using the properties of the input instead of relying on comparison-based sorting.

I still need to practice bucket-based problems to become comfortable implementing this approach independently.

## Conclusion

I solved Top K Frequent Elements using two different approaches. The first approach uses dictionary-based frequency counting and sorting with `O(n log n)` worst-case time complexity. The second approach uses frequency-based buckets to achieve `O(n)` time complexity.

Both approaches helped me strengthen my understanding of dictionaries, sorting, nested lists and algorithm optimization while progressing from Easy to Medium-level problems.