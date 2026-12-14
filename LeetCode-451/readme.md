# LeetCode 451 — Sort Characters By Frequency

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 451 |
| Difficulty | Medium |
| Language | Python |
| Topics | Strings, Hashing, Bucket Sort, Frequency Counting |
| Status | Accepted |
| Date Solved | December 14, 2026 |
| Problem Link | [Sort Characters By Frequency](https://leetcode.com/problems/sort-characters-by-frequency/) |

## Problem Statement

Given a string `s`, sort its characters in decreasing order based on their frequencies.

The frequency of a character is the number of times it appears in the string.

Return the resulting string. If multiple valid answers exist, any of them can be returned.

Characters with the same frequency can appear in any relative order, but all occurrences of an individual character must be grouped together.

## Examples

### Example 1

```python
Input: s = "tree"
Output: "eetr"
```

The character `e` appears twice, while `t` and `r` appear once. Therefore, both `"eert"` and `"eetr"` are valid outputs.

### Example 2

```python
Input: s = "cccaaa"
Output: "cccaaa"
```

Both characters appear three times. Either `"cccaaa"` or `"aaaccc"` is valid, but `"cacaca"` is not.

### Example 3

```python
Input: s = "Aabb"
Output: "bbAa"
```

Uppercase and lowercase characters are treated as different characters.

## Constraints

- `1 <= s.length <= 5 * 10^5`
- The string consists of uppercase English letters, lowercase English letters and digits.

---

## Approach — Dictionary and Bucket Sort

### Initial Thought Process

After solving Top K Frequent Elements, I wanted to apply the bucket sort technique to another problem involving frequency counting.

Both problems involve arranging elements according to their frequencies. However, the main difference is that Top K Frequent Elements requires returning selected elements only once, whereas this problem requires repeating every character according to its original frequency.

I started by counting the occurrences of each character using a dictionary.

Instead of sorting the dictionary, I created buckets where each index represents a frequency. Characters with the same frequency are stored together in the corresponding bucket.

I then traversed the buckets backwards and reconstructed the string by repeating each character according to its frequency.

## Algorithm

1. Initialize an empty dictionary named `freq`.
2. Initialize two empty lists, `bucket` and `result`.
3. Traverse the input string and count the frequency of each character.
4. Create `n + 1` empty buckets, where `n` is the length of the string.
5. Traverse the frequency dictionary.
6. Place each character inside the bucket corresponding to its frequency.
7. Traverse the buckets from the highest index to the lowest.
8. Repeat each character according to its bucket index.
9. Append the repeated characters to the result list.
10. Join the result list into a string and return it.

## Python Solution

```python
class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        bucket = []
        result = []

        for i in s:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        for i in range(len(s) + 1):
            bucket.append([])

        for key, value in freq.items():
            bucket[value].append(key)

        for i in range(len(bucket)-1,0,-1):
            for j in bucket[i]:
                result.append(j * i)

        return "".join(result)
```

## Dry Run

### Input

```python
s = "tree"
```

### Step 1 — Frequency Counting

| Iteration | Character | Frequency Dictionary |
|---:|---|---|
| 1 | t | `{'t': 1}` |
| 2 | r | `{'t': 1, 'r': 1}` |
| 3 | e | `{'t': 1, 'r': 1, 'e': 1}` |
| 4 | e | `{'t': 1, 'r': 1, 'e': 2}` |

Final dictionary:

```python
freq = {'t': 1, 'r': 1, 'e': 2}
```

### Step 2 — Bucket Initialization

The input string contains four characters.

Therefore, five buckets are created to accommodate every possible frequency from 0 to 4.

```python
bucket = [[], [], [], [], []]
```

### Step 3 — Bucket Population

| Character | Frequency | Operation |
|---|---:|---|
| t | 1 | `bucket[1].append('t')` |
| r | 1 | `bucket[1].append('r')` |
| e | 2 | `bucket[2].append('e')` |

Final bucket structure:

```python
bucket = [[], ['t', 'r'], ['e'], [], []]
```

### Step 4 — Backward Traversal

| Bucket Index | Characters | Operation | Result |
|---:|---|---|---|
| 4 | `[]` | No operation | `[]` |
| 3 | `[]` | No operation | `[]` |
| 2 | `['e']` | `'e' * 2` | `['ee']` |
| 1 | `['t', 'r']` | `'t' * 1` | `['ee', 't']` |
| 1 | `['t', 'r']` | `'r' * 1` | `['ee', 't', 'r']` |

### Step 5 — Join the Result

```python
result = ['ee', 't', 'r']

return "".join(result)
```

### Final Output

```python
"eetr"
```

## Visual Representation

```text
              Input: "tree"
                    |
                    v
             Frequency Counting
                    |
                    v
       {'t': 1, 'r': 1, 'e': 2}
                    |
                    v
              Bucket Creation

 Index      0       1        2       3      4
         +------+--------+-------+------+------+
 Bucket  |  []  | [t, r] |  [e]  |  []  |  []  |
         +------+--------+-------+------+------+
                    <-----------------------
                       Backward Traversal

                    |
                    v
             Repeat Characters

               e * 2 = ee
               t * 1 = t
               r * 1 = r

                    |
                    v
             ['ee', 't', 'r']
                    |
                    v
                "".join()
                    |
                    v
              Output: "eetr"
```

## Mistakes Faced During Implementation

### 1. Repeating an Entire List

My first attempt was:

```python
result.append(bucket[i] * i)
```

I initially assumed that multiplying the bucket by its index would repeat the characters and allow me to join them into a string.

However, `bucket[i]` is a list, not a string.

For the input `"tree"`, this produced:

```python
result = [['e', 'e'], ['t', 'r']]
```

Attempting to join this result caused a runtime error.

```text
TypeError: sequence item 0: expected str instance, list found
```

This helped me understand the difference between repeating a list and repeating a string.

### 2. Joining Characters Before Repetition

My next attempt was:

```python
result.append("".join(bucket[i]) * i)
```

This worked for the sample input `"tree"` but failed when multiple characters shared a frequency greater than one.

#### Failing Test Case

```python
s = "aabb"
```

The frequency dictionary becomes:

```python
freq = {'a': 2, 'b': 2}
```

Both characters are stored in the same bucket.

```python
bucket[2] = ['a', 'b']
```

My implementation performed the following operation:

```python
"".join(['a', 'b']) * 2
```

Actual output:

```python
"abab"
```

Expected output:

```python
"aabb"
```

Although the character frequencies were preserved, identical characters were not grouped together.

### 3. Repeating Characters Individually

With guidance, I understood that each character must be accessed individually before multiplying it by its frequency.

The corrected implementation uses a nested loop:

```python
for i in range(len(bucket)-1,0,-1):
    for j in bucket[i]:
        result.append(j * i)
```

For the same failing input:

```python
'a' * 2 = "aa"
'b' * 2 = "bb"
```

Result:

```python
['aa', 'bb']
```

After joining:

```python
"aabb"
```

### 4. Unnecessary Empty Bucket Check

I initially included an additional condition:

```python
if bucket[i] == []:
    continue
```

However, the inner loop automatically performs zero iterations when the bucket is empty.

Therefore, the additional condition was unnecessary and was removed from the final implementation.

---

## Concepts Used

### Dictionary-Based Frequency Counting

```python
if i in freq:
    freq[i] += 1
else:
    freq[i] = 1
```

Stores the number of occurrences of every distinct character.

### Frequency-Based Buckets

```python
for key, value in freq.items():
    bucket[value].append(key)
```

The character frequency is used as the bucket index, and characters sharing the same frequency are grouped together.

### String Multiplication

```python
result.append(j * i)
```

Python allows a string to be repeated using the multiplication operator.

For example:

```python
"e" * 2  # "ee"
"a" * 4  # "aaaa"
```

This avoids explicitly writing another loop to repeat each character.

### Backward Traversal

```python
range(len(bucket)-1,0,-1)
```

Traverses the buckets from the highest possible frequency to the lowest positive frequency.

### String Joining

```python
return "".join(result)
```

Combines the generated character groups into a single string.

## Why This Approach Works

Every character is placed inside exactly one bucket according to its frequency.

Because the buckets are traversed in descending order, characters with higher frequencies are processed before characters with lower frequencies.

Each character is repeated exactly as many times as it appeared in the original string.

Therefore, the final string preserves every original character and arranges all character groups in decreasing order of frequency.

## Complexity Analysis

Let:

- `n` be the length of the input string.
- `m` be the number of distinct characters.

### Time Complexity

| Operation | Complexity |
|---|---|
| Frequency counting | O(n) |
| Bucket initialization | O(n) |
| Bucket population | O(m) |
| Backward bucket traversal | O(n) |
| Accessing distinct characters | O(m) |
| String repetition | O(n) |
| Joining the result | O(n) |

Since the number of distinct characters cannot exceed the input length:

```text
m <= n
```

The total time complexity is:

```text
O(n + n + m + n + m + n + n)
= O(5n + 2m)
= O(n)
```

**Final Time Complexity: O(n)**

### Why the Nested Loops Are Not O(n²)

The final implementation contains nested loops:

```python
for i in range(len(bucket)-1,0,-1):
    for j in bucket[i]:
        result.append(j * i)
```

However, the inner loop does not traverse every character during each outer iteration.

Each distinct character belongs to exactly one bucket and is accessed once.

Additionally, the total number of characters generated through string multiplication is exactly equal to the original string length.

Therefore, the combined operation remains linear.

### Space Complexity

Additional memory is required for the following:

| Data Structure | Space Complexity |
|---|---|
| Frequency dictionary | O(m) |
| Bucket list | O(n) |
| Repeated character strings | O(n) |
| Final output string | O(n) |

```text
O(m + n + n + n)
= O(n)
```

**Final Auxiliary Space Complexity: O(n)**

Even though the character set is limited to 62 possible characters, the bucket structure contains `n + 1` lists. Therefore, the overall auxiliary space remains linear.

## Test Cases

| Input | Valid Output | Scenario |
|---|---|---|
| `"tree"` | `"eetr"` | Different character frequencies |
| `"cccaaa"` | `"cccaaa"` | Equal frequencies |
| `"aabb"` | `"aabb"` | Multiple characters in one bucket |
| `"banana"` | `"aaannb"` | Multiple frequency levels |
| `"Aabb"` | `"bbAa"` | Case sensitivity |
| `"a"` | `"a"` | Single character |
| `"aaaaa"` | `"aaaaa"` | Maximum frequency |
| `"abcd"` | `"abcd"` | All characters are unique |
| `"1122333"` | `"3331122"` | Numeric characters |
| `"aA"` | `"aA"` | Uppercase and lowercase distinction |

Multiple output arrangements are valid when characters have the same frequency.

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 33/33 |
| Runtime | 37 ms |
| Runtime Beats | 9.34% |
| Memory Usage | 28.36 MB |
| Memory Beats | 6.85% |
| Language | Python 3 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(n) |
| Submission Date | December 14, 2026 |
| Submission Time | 10:54 PM |

## Performance Analysis

Although the solution achieves linear time complexity, the measured runtime and memory performance are relatively low compared to other submissions.

One possible reason is that the implementation creates `n + 1` separate lists, even though the number of distinct characters is limited to 62.

For large inputs, many buckets may remain empty, resulting in unnecessary memory allocation and traversal overhead.

This demonstrates that asymptotic complexity alone does not determine practical execution performance.

## Possible Improvements

### Reduce Unnecessary Bucket Allocation

Instead of allocating buckets based on the entire string length, the number of buckets could be based on the maximum frequency present in the dictionary.

This could reduce unnecessary bucket creation for inputs containing many different characters.

### Dictionary Sorting

Another possible approach is sorting the distinct characters according to their frequencies.

Its general time complexity would be:

```text
O(n + m log m)
```

Since this problem contains at most 62 distinct characters, sorting those characters could be more practical than creating a large number of empty buckets while still achieving linear overall time under the given constraints.

These are possible improvements to explore later and were not part of my accepted submission.

## Comparison With LeetCode 347

| Feature | Top K Frequent Elements | Sort Characters By Frequency |
|---|---|---|
| Input | Integer array | String |
| Frequency Counting | Dictionary | Dictionary |
| Bucket Index | Element frequency | Character frequency |
| Traversal | Descending order | Descending order |
| Output | Selected elements | Reconstructed string |
| Repetition Required | No | Yes |
| Termination | After collecting k elements | After processing all buckets |
| Time Complexity | O(n) | O(n) |
| Space Complexity | O(n) | O(n) |

## Key Learnings

- Applying a previously learned algorithm to a different problem.
- Independently implementing frequency-based bucket creation.
- Understanding the difference between string and list multiplication.
- Repeating individual characters according to their frequencies.
- Handling multiple characters within the same bucket.
- Reconstructing strings using `join()`.
- Understanding why nested loops do not always result in quadratic complexity.
- Recognizing unnecessary memory allocation.
- Understanding the difference between theoretical complexity and measured performance.

## Personal Takeaway

While solving Top K Frequent Elements, I required considerable guidance to understand and implement bucket sort.

In this problem, I was able to independently recall frequency counting, bucket initialization, bucket population and backward traversal.

I initially struggled with reconstructing the final string because I attempted to repeat entire buckets instead of individual characters.

After understanding string multiplication and receiving guidance on the nested traversal, I corrected the implementation and successfully submitted the solution.

This problem helped me recognize that learning an algorithm is not just about remembering its implementation. It is also about understanding how to adapt the same concept to different problem requirements.

Compared to my previous Medium problem, I was able to implement a larger portion of the solution independently.

## Conclusion

I solved Sort Characters By Frequency using dictionary-based frequency counting and bucket sort.

The solution achieves `O(n)` time complexity and `O(n)` auxiliary space complexity.

This problem strengthened my understanding of bucket sort, nested lists, string manipulation and algorithm adaptation while helping me progress further into Medium-level problem-solving.