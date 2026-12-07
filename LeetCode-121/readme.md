# LeetCode 121 — Best Time to Buy and Sell Stock

**Difficulty:** Easy  
**Topics:** Array, Minimum Tracking, Dynamic Programming  
**Language:** Python 3  
**Status:** Accepted  
**Problem Link:** [LeetCode #121](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)

## Problem Description

Given an array `prices`, where `prices[i]` represents the price of a stock on the `i`th day, determine the maximum profit that can be achieved by completing one transaction.

A transaction consists of buying one stock and selling it on a different, later day.

Return the maximum possible profit. If no profitable transaction is possible, return `0`.

### Example 1

**Input:**

```python
prices = [7, 1, 5, 3, 6, 4]
```

**Output:**

```text
5
```

**Explanation:**

- Buy on day 2 at price `1`.
- Sell on day 5 at price `6`.
- Maximum profit = `6 - 1 = 5`.

### Example 2

**Input:**

```python
prices = [7, 6, 4, 3, 1]
```

**Output:**

```text
0
```

**Explanation:**

Stock prices continuously decrease, so no profitable transaction is possible.

### Constraints

- `1 <= prices.length <= 10^5`
- `0 <= prices[i] <= 10^4`

---

## Approach 1 — Brute Force Using Nested Loops

### Idea

The brute-force approach considers every possible combination of buying and selling days.

For every buying day, traverse all subsequent selling days, calculate the profit, and maintain the maximum profit encountered.

### Algorithm

1. Initialize `max_profit` to `0`.
2. Use an outer loop to select each possible buying day.
3. Use an inner loop to select possible selling days.
4. Calculate the current profit by subtracting the buying price from the selling price.
5. Update `max_profit` whenever a greater profit is found.
6. Return the maximum profit.

### Original Brute-Force Implementation

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0

        for i in range(len(prices)):
            for j in range(i, len(prices)):
                current_profit = prices[j] - prices[i]

                if current_profit > max_profit:
                    max_profit = current_profit

        return max_profit
```

The original implementation also compares an element with itself. This produces a profit of zero and does not affect correctness.

The inner loop can be improved to start at `i + 1`:

```python
for j in range(i + 1, len(prices)):
```

This eliminates unnecessary same-day comparisons and ensures that every selling day occurs strictly after the buying day.

### Dry Run

**Input:**

```python
prices = [10, 2, 8, 1, 4]
```

Initial value:

```python
max_profit = 0
```

The following table shows the comparisons after eliminating same-day transactions.

| Buy Index | Sell Index | Buying Price | Selling Price | Current Profit | Maximum Profit |
|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 10 | 2 | -8 | 0 |
| 0 | 2 | 10 | 8 | -2 | 0 |
| 0 | 3 | 10 | 1 | -9 | 0 |
| 0 | 4 | 10 | 4 | -6 | 0 |
| 1 | 2 | 2 | 8 | 6 | 6 |
| 1 | 3 | 2 | 1 | -1 | 6 |
| 1 | 4 | 2 | 4 | 2 | 6 |
| 2 | 3 | 8 | 1 | -7 | 6 |
| 2 | 4 | 8 | 4 | -4 | 6 |
| 3 | 4 | 1 | 4 | 3 | 6 |

**Final Output:** `6`

The maximum profit is achieved by buying at price `2` and selling at price `8`.

### Complexity Analysis

#### Time Complexity — O(n²)

For an array containing `n` elements, the improved nested loops perform:

`(n - 1) + (n - 2) + ... + 1`

The total number of comparisons is:

`n(n - 1) / 2`

Therefore:

**Time Complexity: O(n²)**

#### Auxiliary Space Complexity — O(1)

The algorithm uses only a fixed number of variables:

- `max_profit`
- `current_profit`
- `i`
- `j`

No additional arrays or data structures are created.

**Auxiliary Space Complexity: O(1)**

### Limitations

Although the brute-force approach is logically correct, its quadratic time complexity makes it inefficient for large inputs.

For an array containing 100,000 elements, even the improved version would perform 4,999,950,000 pair comparisons.

This can exceed the execution time limit, making optimization necessary.

---

## Approach 2 — Optimized Single-Traversal Solution

### Idea

Instead of checking every possible buying and selling combination, maintain the minimum stock price encountered so far.

For each current selling price, the best potential buying price is the smallest price encountered before it.

This eliminates the need to repeatedly examine previous elements.

Two important values are maintained:

- `minimum`: The lowest stock price encountered so far.
- `max_profit`: The highest profit encountered so far.

### Algorithm

1. Initialize `max_profit` to `0`.
2. Initialize `minimum` with the first stock price.
3. Traverse the array starting from index `1`.
4. If the current stock price is smaller than `minimum`, update `minimum`.
5. Calculate the current profit by subtracting `minimum` from the current stock price.
6. If the current profit exceeds `max_profit`, update `max_profit`.
7. Return `max_profit` after completing the traversal.

## Python Code — Accepted Optimized Solution

```python
class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        max_profit = 0
        minimum = prices[0]

        for i in range(1, len(prices)):
            if prices[i] < minimum:
                minimum = prices[i]

            current_profit = prices[i] - minimum

            if current_profit > max_profit:
                max_profit = current_profit

        return max_profit
```

**Submission Status: Accepted — 213 / 213 test cases passed**

---

## Step-by-Step Explanation

### Step 1 — Initialize Maximum Profit

```python
max_profit = 0
```

The maximum profit is initially zero because completing a transaction is unnecessary when no profitable opportunity exists.

This also prevents the algorithm from returning a negative profit.

### Step 2 — Initialize the Minimum Price

```python
minimum = prices[0]
```

The first stock price is used as the initial minimum buying price.

### Step 3 — Traverse the Array

```python
for i in range(1, len(prices)):
```

Start from the second element because the first element is already stored in `minimum`.

Each subsequent element is considered as a potential selling price.

### Step 4 — Update the Minimum Buying Price

```python
if prices[i] < minimum:
    minimum = prices[i]
```

Whenever a lower stock price is encountered, update the minimum.

This provides a potentially better buying opportunity for future selling days.

### Step 5 — Calculate the Current Profit

```python
current_profit = prices[i] - minimum
```

The current profit represents the difference between the current selling price and the lowest stock price encountered so far.

If the minimum has just been updated to the current price, the calculated profit is zero. This does not create an invalid profitable transaction because the maximum profit is never updated by a zero-profit transaction.

### Step 6 — Update Maximum Profit

```python
if current_profit > max_profit:
    max_profit = current_profit
```

If the current profit is larger than the previously recorded maximum profit, update it.

### Step 7 — Return the Result

```python
return max_profit
```

After traversing the entire array, return the maximum possible profit.

---

## Dry Run — Optimized Approach

**Input:**

```python
prices = [10, 2, 8, 1, 4]
```

Initial values:

```python
minimum = 10
max_profit = 0
```

| Index | Current Price | Minimum Price | Current Profit | Maximum Profit |
|---:|---:|---:|---:|---:|
| 0 | 10 | 10 | — | 0 |
| 1 | 2 | 2 | 0 | 0 |
| 2 | 8 | 2 | 6 | 6 |
| 3 | 1 | 1 | 0 | 6 |
| 4 | 4 | 1 | 3 | 6 |

### Iteration Breakdown

**Index 1 — Price = 2**

- `2 < 10`
- Update `minimum = 2`.
- Current profit = `2 - 2 = 0`.
- Maximum profit remains `0`.

**Index 2 — Price = 8**

- `8 > 2`
- Minimum remains `2`.
- Current profit = `8 - 2 = 6`.
- Update `max_profit = 6`.

**Index 3 — Price = 1**

- `1 < 2`
- Update `minimum = 1`.
- Current profit = `1 - 1 = 0`.
- Maximum profit remains `6`.

**Index 4 — Price = 4**

- `4 > 1`
- Minimum remains `1`.
- Current profit = `4 - 1 = 3`.
- Since `3 < 6`, maximum profit remains unchanged.

**Final Output:** `6`

---

## Edge Case — Decreasing Stock Prices

**Input:**

```python
prices = [7, 6, 4, 3, 1]
```

| Index | Current Price | Minimum Price | Current Profit | Maximum Profit |
|---:|---:|---:|---:|---:|
| 0 | 7 | 7 | — | 0 |
| 1 | 6 | 6 | 0 | 0 |
| 2 | 4 | 4 | 0 | 0 |
| 3 | 3 | 3 | 0 | 0 |
| 4 | 1 | 1 | 0 | 0 |

Every new element becomes the minimum price.

No positive profit is discovered.

**Output:** `0`

---

## Edge Case — Single Stock Price

**Input:**

```python
prices = [5]
```

Initial values:

```python
minimum = 5
max_profit = 0
```

The loop does not execute because the array contains only one element.

Since buying and selling require different days, no transaction is possible.

**Output:** `0`

---

## Why the Optimized Algorithm Works

For any selling day, the maximum possible profit is obtained by subtracting the smallest valid buying price from the current selling price.

The algorithm maintains the minimum price encountered during traversal, eliminating the need to search previous elements repeatedly.

After processing each element:

- `minimum` represents the smallest price encountered so far.
- `max_profit` represents the greatest nonnegative profit achievable within the processed portion of the array.

Since every possible selling day is considered, the algorithm discovers the global maximum profit.

The original ordering is preserved throughout the traversal.

---

## Why Sorting Is Not Suitable

Sorting changes the chronological order of stock prices.

Consider:

```python
prices = [7, 6, 4, 3, 1]
```

After sorting:

```python
prices = [1, 3, 4, 6, 7]
```

Subtracting the smallest price from the largest would produce:

```text
7 - 1 = 6
```

However, in the original array, price `7` occurs before price `1`.

Selling before buying violates the problem's requirements.

Therefore, the correct output is `0`.

The minimum-tracking approach avoids this issue by processing prices in their original order.

---

## Complexity Analysis — Optimized Approach

### Time Complexity — O(n)

The algorithm traverses the array once.

Each iteration performs a constant number of operations:

- Price comparison
- Minimum value update
- Profit calculation
- Maximum profit comparison

Therefore:

`T(n) = O(n)`

**Final Time Complexity: O(n)**

### Auxiliary Space Complexity — O(1)

The algorithm uses only a fixed number of variables:

- `max_profit`
- `minimum`
- `current_profit`
- `i`

No additional arrays, dictionaries, or other data structures are required.

**Final Auxiliary Space Complexity: O(1)**

The optimized solution is asymptotically optimal because the stock prices must be examined in the worst case to determine the maximum possible profit.

---

## Approach Comparison

| Metric | Brute Force | Optimized Minimum Tracking |
|---|---|---|
| Time complexity | O(n²) | O(n) |
| Auxiliary space | O(1) | O(1) |
| Nested loops | Yes | No |
| Array traversals | Repeated | Single |
| Additional data structures | None | None |
| Preserves chronological order | Yes | Yes |
| Suitable for large inputs | No | Yes |
| LeetCode acceptance | Not submitted | Accepted |

### Performance Scaling

| Input Size | Brute-Force Valid Pair Comparisons | Optimized Loop Iterations |
|---:|---:|---:|
| 10 | 45 | 9 |
| 100 | 4,950 | 99 |
| 1,000 | 499,500 | 999 |
| 10,000 | 49,995,000 | 9,999 |
| 100,000 | 4,999,950,000 | 99,999 |

These theoretical counts demonstrate how eliminating nested loops significantly improves scalability.

---

## LeetCode Submission Results

The following performance metrics belong to the optimized single-traversal implementation.

| Metric | Result |
|---|---|
| Submission status | Accepted |
| Test cases passed | 213 / 213 |
| Runtime | 42 ms |
| Runtime beats | 68.11% |
| Memory usage | 28.62 MB |
| Memory beats | 39.33% |
| Language | Python 3 |
| Time complexity | O(n) |
| Auxiliary space complexity | O(1) |
| Submission date | December 7, 2026 |
| Submission time | 13:40 |

Runtime and memory percentiles may vary between submissions due to execution-environment differences.

The reported memory usage includes the input and execution environment, whereas auxiliary space complexity measures the additional memory required by the algorithm.

---

## Test Cases

| Input | Expected Output | Purpose |
|---|---:|---|
| `[7, 1, 5, 3, 6, 4]` | 5 | Standard profitable transaction |
| `[7, 6, 4, 3, 1]` | 0 | Decreasing prices |
| `[10, 2, 8, 1, 4]` | 6 | Multiple buying opportunities |
| `[2, 4, 1]` | 2 | Minimum occurs after best transaction |
| `[3, 3, 3]` | 0 | Identical prices |
| `[5]` | 0 | Single element |
| `[2, 1, 2, 0, 1]` | 1 | Changing minimum prices |
| `[1, 2, 3, 4, 5]` | 4 | Increasing prices |
| `[1, 2, 10, 3]` | 9 | Maximum price occurs before the last element |
| `[0, 10]` | 10 | Zero buying price |
| `[10, 0]` | 0 | No profitable transaction |
| `[5, 1, 8, 2, 10]` | 9 | Multiple profitable opportunities |

---

## Key Learnings

- Using nested loops to systematically explore possible combinations.
- Understanding the difference between brute-force and optimized algorithms.
- Maintaining a running minimum during array traversal.
- Tracking multiple variables simultaneously.
- Preserving the original order of array elements.
- Recognizing unnecessary repeated comparisons.
- Handling decreasing arrays, duplicate values, and single-element inputs.
- Understanding why a global minimum cannot always be paired with a global maximum.
- Reducing quadratic time complexity to linear time complexity.
- Developing algorithms with constant auxiliary space.
- Recognizing that efficient algorithms often retain useful information from previous iterations.

---

## Related Problem

### LeetCode #2016 — Maximum Difference Between Increasing Elements

[Problem Link](https://leetcode.com/problems/maximum-difference-between-increasing-elements/)

Both problems use the running-minimum pattern to maximize the difference between a current element and an earlier element.

The primary difference is their return condition when no valid increasing pair exists.

| Problem | Return Value When No Valid Pair Exists |
|---|---:|
| LeetCode #2016 | -1 |
| LeetCode #121 | 0 |

This demonstrates how the same algorithmic pattern can be applied to different problems with minor changes in implementation.

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Pattern:** Running Minimum and Maximum Difference  
**Difficulty:** Easy

This problem strengthens position-dependent value tracking and demonstrates how information collected during previous iterations can eliminate unnecessary computations.

---

## Personal Reflection

My initial approach attempted to compare elements using pointers moving from opposite ends of the array.

However, this approach could miss valid buying and selling combinations and could also violate the chronological ordering requirement.

I then developed a brute-force solution using nested loops to systematically examine possible transactions.

Although this approach produced correct results, its O(n²) time complexity made it unsuitable for large inputs.

The optimized approach maintains the minimum buying price encountered so far and calculates the potential profit for each current stock price.

This eliminates the need to repeatedly examine previous elements and reduces the time complexity to O(n).

The most important lesson from this problem is that retaining useful information during traversal can replace repeated searching and significantly improve algorithm efficiency.

---

## Conclusion

The brute-force approach establishes correctness by examining all possible transactions.

The optimized minimum-tracking approach achieves the same result using a single traversal and constant auxiliary space.

**Optimization Achieved:**

- Time complexity: O(n²) → O(n)
- Auxiliary space complexity: O(1) → O(1)
- Nested loops → Single loop
- Final submission: Accepted — 213 / 213 test cases passed.