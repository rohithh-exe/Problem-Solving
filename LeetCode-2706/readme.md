# LeetCode 2706 — Buy Two Chocolates

**Difficulty:** Easy  
**Topics:** Array, Sorting, Greedy, Minimum Value Tracking  
**Language:** Python 3  
**Status:** Accepted  
**Problem Link:** [LeetCode #2706](https://leetcode.com/problems/buy-two-chocolates/)

---

## Problem Description

Given an integer array `prices`, where each element represents the price of a chocolate, and an integer `money` representing the available budget, purchase exactly two chocolates while maximizing the amount of money remaining.

The remaining money must be non-negative.

If it is impossible to purchase two chocolates within the available budget, return the original amount of money.

Two different chocolates may have the same price.

### Example 1

**Input:**

```python
prices = [1, 2, 2]
money = 3
```

**Output:**

```text
0
```

**Explanation:**

Purchase chocolates costing `1` and `2`.

```text
Total cost = 1 + 2 = 3
Remaining money = 3 - 3 = 0
```

### Example 2

**Input:**

```python
prices = [3, 2, 3]
money = 3
```

**Output:**

```text
3
```

**Explanation:**

The minimum possible cost of purchasing two chocolates is:

```text
2 + 3 = 5
```

Since the available money is only `3`, purchasing two chocolates is impossible.

Therefore, the original amount is returned.

### Constraints

- `2 <= prices.length <= 100`
- `1 <= prices[i] <= 100`
- `1 <= money <= 100`

---

## Key Observation

To maximize the remaining money, the total amount spent must be minimized.

Therefore, the optimal purchase consists of the two cheapest chocolates available.

```text
Minimum purchase cost = First minimum + Second minimum

Remaining money = Available money - Minimum purchase cost
```

If the minimum purchase cost exceeds the available money, no other pair can be affordable.

This is a greedy selection problem because choosing the two cheapest chocolates guarantees the best possible result.

---

## Approach 1 — Sorting

### Initial Idea

The simplest approach is to sort the prices in ascending order.

After sorting:

- Index `0` contains the cheapest chocolate.
- Index `1` contains the second-cheapest chocolate.

Calculate their combined cost and subtract it from the available money if the purchase is affordable.

### Original Implementation

```python
prices = [5,5,5]
money = 10

prices = sorted(prices)

if prices[0] + prices[1] <= money:
    money -= prices[0] + prices[1]

print(money)
```

### LeetCode Implementation

```python
class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        prices = sorted(prices)
        if prices[0] + prices[1] <= money:
            money -= prices[0] + prices[1]
        return money
```

### Algorithm

1. Sort the array in ascending order.
2. Select the first two elements.
3. Calculate their combined price.
4. Check whether the combined price is within the available budget.
5. If affordable, subtract the combined price from `money`.
6. Otherwise, leave `money` unchanged.
7. Return the remaining money.

---

## Dry Run — Sorting Approach

**Input:**

```python
prices = [5, 3, 4, 1]
money = 4
```

### Step 1 — Sort the Array

```python
prices = sorted(prices)
```

| State | Array |
|---|---|
| Original | `[5,3,4,1]` |
| Sorted | `[1,3,4,5]` |

### Step 2 — Select the Two Cheapest Chocolates

```text
prices[0] = 1
prices[1] = 3
```

### Step 3 — Calculate the Total Cost

```text
Total cost = 1 + 3
           = 4
```

### Step 4 — Check Affordability

```text
4 <= 4 → True
```

### Step 5 — Calculate the Remaining Money

```text
money = 4 - 4
      = 0
```

**Final Output:** `0`

---

## Complexity Analysis — Sorting Approach

Let `n` represent the number of chocolates.

### Time Complexity — O(n log n)

Python's `sorted()` function requires O(n log n) time in the worst case.

Accessing the first two elements, performing addition, checking affordability, and subtracting the cost all require constant time.

```text
Total time = O(n log n) + O(1)
           = O(n log n)
```

### Auxiliary Space Complexity — O(n)

The `sorted()` function creates a new list containing all `n` elements.

Python's sorting algorithm can also require linear temporary storage in the worst case.

**Final Complexity:**

- **Time:** O(n log n)
- **Auxiliary Space:** O(n)

---

## Approach 2 — Optimized Two-Minimum Tracking

### Optimization Idea

Sorting arranges every element in the array.

However, this problem requires only the two smallest values, not the complete sorted order.

Instead of sorting, maintain two variables:

```text
f = Smallest price
s = Second-smallest price
```

Traverse the array and update these variables whenever a smaller value is encountered.

This eliminates unnecessary sorting and avoids creating an additional array.

---

## Development and Debugging Process

### Attempt 1 — Tracking Only the First Minimum

```python
prices = [5,3,4,1]
money = 4

firstmin = prices[0]
secmin = prices[0]

for i in range(1,len(prices)):
    if prices[i] <= firstmin:
        secmin = firstmin
        firstmin = prices[i]

if firstmin + secmin <= money:
    money -= (firstmin + secmin)

print(money)
```

The initial idea was to update the second minimum whenever a new minimum was discovered.

However, this implementation contained two issues.

1. Both minimum variables were initialized using the same chocolate.
2. The second minimum was not updated when a price was greater than the first minimum but smaller than the current second minimum.

### Failing Test Case 1

```python
prices = [1,5]
money = 10
```

| Variable | Initial Value |
|---|---:|
| `firstmin` | 1 |
| `secmin` | 1 |

The only remaining price is `5`.

```text
5 <= 1 → False
```

Neither variable is updated.

```text
Calculated purchase cost = 1 + 1 = 2
Returned money = 10 - 2 = 8
```

**Expected Output:** `4`  
**Actual Output:** `8`

The implementation incorrectly used the same chocolate twice.

### Failing Test Case 2

```python
prices = [5,1,2]
money = 3
```

| Index | Price | First Minimum | Second Minimum |
|---:|---:|---:|---:|
| Initial | — | 5 | 5 |
| 1 | 1 | 1 | 5 |
| 2 | 2 | 1 | 5 |

The price `2` should replace the second minimum.

However, the original condition only updates variables when a new first minimum is found.

```text
Calculated cost = 1 + 5 = 6
Correct cost = 1 + 2 = 3
```

**Expected Output:** `0`  
**Actual Output:** `3`

### Lesson Learned

Finding multiple extreme values requires tracking and updating each value appropriately.

A value does not need to become the new global minimum to qualify as the new second minimum.

---

## Attempt 2 — Adding a Second-Minimum Condition

```python
prices = [5,1,2]
money = 3

firstmin = prices[0]
secmin = prices[0]

for i in range(1,len(prices)):
    if prices[i] < firstmin:
        secmin = firstmin
        firstmin = prices[i]
    elif prices[i] < secmin:
        secmin = prices[i]

if firstmin + secmin <= money:
    money -= (firstmin + secmin)

print(money)
```

The additional `elif` condition allows the second minimum to be updated independently.

```python
elif prices[i] < secmin:
    secmin = prices[i]
```

### Corrected Test Case

```python
prices = [5,1,2]
money = 3
```

| Index | Price | First Minimum | Second Minimum |
|---:|---:|---:|---:|
| Initial | — | 5 | 5 |
| 1 | 1 | 1 | 5 |
| 2 | 2 | 1 | 2 |

```text
Total cost = 1 + 2 = 3
Remaining money = 3 - 3 = 0
```

**Output:** `0`

This corrected the second-minimum update problem.

However, the initialization issue remained.

For the input:

```python
prices = [1,5]
money = 10
```

Both variables still begin with the value `1`, incorrectly representing the same chocolate twice.

---

## Attempt 3 — Correcting Initialization

The remaining issue was resolved by initializing the variables using two different array positions.

```python
firstmin = prices[0]
secmin = prices[1]
```

This ensures that the initial values represent two different chocolates.

The traversal begins at index `1`, allowing the first two elements to be placed in their correct order when necessary.

After processing index `1`, the variables represent the smallest and second-smallest values among the first two elements.

Subsequent iterations maintain this relationship.

---

## Python Solution — Final Accepted Implementation

```python
class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        f = prices[0]
        s = prices[1]
        for i in range(1,len(prices)):
            if prices[i] < f:
                s = f
                f = prices[i]
            elif prices[i] < s:
                s = prices[i]
        if f + s <= money:
            money -= f + s
        return money
```

**Submission Status: Accepted — 2003 / 2003 test cases passed**

---

## Step-by-Step Explanation

### Step 1 — Initialize Two Tracking Variables

```python
f = prices[0]
s = prices[1]
```

The problem guarantees that the array contains at least two elements.

Therefore, accessing indices `0` and `1` is safe.

Unlike initializing both variables with `prices[0]`, this initialization represents two separate chocolates.

The variables are not necessarily ordered initially. The first loop iteration establishes the correct order.

### Step 2 — Traverse the Array

```python
for i in range(1,len(prices)):
```

The loop begins at index `1` to ensure the first two prices are compared.

It then processes the remaining prices to maintain the two smallest values.

### Step 3 — Handle a New First Minimum

```python
if prices[i] < f:
    s = f
    f = prices[i]
```

When the current price is smaller than the existing first minimum:

1. Move the previous first minimum into `s`.
2. Update `f` with the new minimum.

For example:

```text
f = 3
s = 5
Current price = 1
```

After updating:

```text
f = 1
s = 3
```

The previous minimum becomes the second minimum.

### Importance of Assignment Order

The order of the assignments is important.

```python
s = f
f = prices[i]
```

The previous value of `f` must be preserved before updating it.

Reversing these assignments could incorrectly store the new minimum in both variables.

### Step 4 — Handle a New Second Minimum

```python
elif prices[i] < s:
    s = prices[i]
```

If the current price does not become the new first minimum but is smaller than the second minimum, only `s` needs to be updated.

For example:

```text
f = 1
s = 5
Current price = 3
```

After updating:

```text
f = 1
s = 3
```

The smallest price remains unchanged.

### Step 5 — Check Affordability

```python
if f + s <= money:
```

The combined price of the two cheapest chocolates is compared with the available budget.

The `<=` operator is required because spending the entire budget is allowed.

### Step 6 — Calculate the Remaining Money

```python
money -= f + s
```

If the purchase is affordable, subtract the minimum possible purchase cost.

Otherwise, the original amount remains unchanged.

### Step 7 — Return the Result

```python
return money
```

The returned value represents the maximum possible remaining money.

---

## Dry Run — Optimized Approach

### Example 1 — Unsorted Array

**Input:**

```python
prices = [5,3,4,1]
money = 4
```

### Initialization

```text
f = 5
s = 3
money = 4
```

### Iteration Table

| Index | Current Price | Condition | First Minimum (`f`) | Second Minimum (`s`) |
|---:|---:|---|---:|---:|
| Initial | — | Initialization | 5 | 3 |
| 1 | 3 | `3 < 5` | 3 | 5 |
| 2 | 4 | `4 < 5` through `elif` | 3 | 4 |
| 3 | 1 | `1 < 3` | 1 | 3 |

### Iteration 1

```text
Current price = 3

3 < 5 → True

s = 5
f = 3
```

### Iteration 2

```text
Current price = 4

4 < 3 → False
4 < 5 → True

f = 3
s = 4
```

### Iteration 3

```text
Current price = 1

1 < 3 → True

s = 3
f = 1
```

### Final Minimum Values

```text
First minimum = 1
Second minimum = 3
```

### Calculate Remaining Money

```text
Total cost = 1 + 3 = 4
Available money = 4

4 <= 4 → True

Remaining money = 4 - 4 = 0
```

**Final Output:** `0`

---

## Dry Run — Duplicate Minimum Values

**Input:**

```python
prices = [2,2,5,8]
money = 5
```

### Initialization

```text
f = 2
s = 2
```

Although both variables have the same numerical value, they represent two different chocolates.

| Index | Price | First Minimum | Second Minimum |
|---:|---:|---:|---:|
| Initial | — | 2 | 2 |
| 1 | 2 | 2 | 2 |
| 2 | 5 | 2 | 2 |
| 3 | 8 | 2 | 2 |

```text
Total cost = 2 + 2 = 4
Remaining money = 5 - 4 = 1
```

**Final Output:** `1`

Duplicate minimum values are valid because the problem requires two different chocolates, not two different prices.

---

## Dry Run — Second Minimum Update

**Input:**

```python
prices = [5,1,3,2]
money = 10
```

| Index | Price | First Minimum | Second Minimum |
|---:|---:|---:|---:|
| Initial | — | 5 | 1 |
| 1 | 1 | 1 | 5 |
| 2 | 3 | 1 | 3 |
| 3 | 2 | 1 | 2 |

```text
Total cost = 1 + 2 = 3
Remaining money = 10 - 3 = 7
```

**Final Output:** `7`

This example demonstrates why the second minimum must be updated even when the first minimum remains unchanged.

---

## Dry Run — Insufficient Budget

**Input:**

```python
prices = [3,2,3]
money = 3
```

| Index | Price | First Minimum | Second Minimum |
|---:|---:|---:|---:|
| Initial | — | 3 | 2 |
| 1 | 2 | 2 | 3 |
| 2 | 3 | 2 | 3 |

```text
Minimum purchase cost = 2 + 3 = 5

5 <= 3 → False
```

The purchase cannot be completed.

**Final Output:** `3`

---

## Proof of Correctness

### Why Choosing the Two Smallest Prices Is Optimal

Suppose the two smallest prices in the array are `a` and `b`, where:

```text
a <= b
```

The sum of any other pair of chocolates cannot be smaller than:

```text
a + b
```

Therefore, selecting these two chocolates minimizes the total amount spent.

Since the remaining money is the original budget minus the purchase cost, minimizing the purchase cost maximizes the remaining money.

If the cheapest pair is unaffordable, every other pair is also unaffordable.

### Loop Invariant

After processing index `1` and after every subsequent iteration:

- `f` contains the smallest price among the processed chocolates.
- `s` contains the second-smallest price among the processed chocolates, counting duplicate values at different indices.

### Base Case

Initially:

```python
f = prices[0]
s = prices[1]
```

During the first iteration, the second element is compared with the first.

If it is smaller, the values are reordered. Otherwise, they remain unchanged.

Consequently, after processing index `1`, the two variables correctly represent the smallest and second-smallest prices among the first two chocolates.

### Inductive Step

For every subsequent price `x`, there are three possibilities.

**Case 1 — x is smaller than the first minimum**

```text
x < f
```

The previous first minimum becomes the second minimum, and `x` becomes the new first minimum.

**Case 2 — x is not smaller than the first minimum but is smaller than the second minimum**

```text
f <= x < s
```

Only the second minimum needs to be updated.

**Case 3 — x is greater than or equal to the second minimum**

```text
x >= s
```

Neither tracked value needs to change.

In every case, the two variables continue to represent the two smallest prices among all processed elements.

After the traversal finishes, `f` and `s` represent the two cheapest chocolates in the complete array.

The final affordability check therefore returns the maximum possible remaining money or the original budget when no pair is affordable.

Thus, the algorithm is correct.

---

## Complexity Analysis — Optimized Approach

Let `n` represent the number of elements in `prices`.

### Time Complexity — O(n)

Initialization takes constant time.

```python
f = prices[0]
s = prices[1]
```

The loop executes `n - 1` times.

```python
for i in range(1,len(prices)):
```

Each iteration performs a constant number of comparisons and assignments.

The final affordability check and return statement also require constant time.

```text
T(n) = O(1) + O(n - 1) + O(1)
     = O(n)
```

**Final Time Complexity:** O(n)

### Auxiliary Space Complexity — O(1)

The algorithm uses only a fixed number of variables:

- `f`
- `s`
- `i`
- `money`

No additional array or input-sized data structure is created.

The auxiliary memory requirement remains constant regardless of the input size.

**Final Auxiliary Space Complexity:** O(1)

### Why Linear Time Is Optimal

Every price may potentially be one of the two cheapest chocolates.

An algorithm that ignores an arbitrary element cannot guarantee that it has identified the cheapest pair for every possible input.

Therefore, an exact solution requires inspecting the input in the worst case, establishing a linear-time lower bound.

The two-minimum tracking approach achieves this bound while using constant auxiliary space.

---

## Edge Cases

### 1. Exactly Two Chocolates

```python
prices = [1,5]
money = 10
```

Both chocolates must be selected.

```text
Remaining money = 10 - (1 + 5) = 4
```

**Output:** `4`

### 2. All Prices Are Identical

```python
prices = [5,5,5]
money = 10
```

Two separate chocolates costing `5` each can be purchased.

**Output:** `0`

### 3. Duplicate Cheapest Prices

```python
prices = [5,2,2,8]
money = 7
```

The two cheapest chocolates both cost `2`.

**Output:** `3`

### 4. Exact Budget

```python
prices = [1,2,2]
money = 3
```

The purchase consumes the entire budget.

**Output:** `0`

### 5. Insufficient Money

```python
prices = [8,9,10]
money = 5
```

No two chocolates are affordable.

**Output:** `5`

### 6. Already Sorted Array

```python
prices = [1,2,3,4,5]
money = 10
```

**Output:** `7`

### 7. Reverse-Sorted Array

```python
prices = [5,4,3,2,1]
money = 10
```

The first and second minimum values must be updated repeatedly.

**Output:** `7`

### 8. Minimum Price Appears at the End

```python
prices = [8,6,4,1]
money = 5
```

The two cheapest chocolates cost `1` and `4`.

**Output:** `0`

---

## Additional Test Cases

| Prices | Money | Expected Output |
|---|---:|---:|
| `[1,2,2]` | 3 | 0 |
| `[3,2,3]` | 3 | 3 |
| `[5,1,3,2]` | 10 | 7 |
| `[2,2,5,8]` | 5 | 1 |
| `[4,7]` | 15 | 4 |
| `[8,6,4,1]` | 5 | 0 |
| `[5,5,5]` | 12 | 2 |
| `[1,5]` | 10 | 4 |
| `[5,1,2]` | 3 | 0 |
| `[1,4,2]` | 3 | 0 |
| `[2,5,3]` | 4 | 4 |
| `[2,5,3]` | 10 | 5 |
| `[3,4,5,6]` | 10 | 3 |
| `[4,1,2,3]` | 6 | 3 |
| `[100,100]` | 100 | 100 |
| `[1,1]` | 2 | 0 |
| `[5,2,2,8]` | 7 | 3 |
| `[1,2,3,4,5]` | 10 | 7 |

### Additional Automated Validation

Both the sorting-based and optimized implementations were compared against an exhaustive pair-selection reference.

The validation covered:

- Array lengths from 2 to 6.
- Every possible arrangement of prices from 1 to 4.
- Budgets from 1 to 10.
- Duplicate prices.
- Affordable and unaffordable purchases.
- Exact-budget purchases.

| Validation Metric | Result |
|---|---:|
| Input and budget combinations | 54,560 |
| Sorting-based solution | All passed |
| Two-minimum tracking solution | All passed |
| Reference method | Exhaustive pair selection |

These additional tests are separate from the official LeetCode submission results.

---

## Comparison of Approaches

| Feature | Sorting Approach | Two-Minimum Tracking |
|---|---|---|
| Time Complexity | O(n log n) | O(n) |
| Auxiliary Space | O(n) | O(1) |
| Sorting Required | Yes | No |
| Additional Array | Yes | No |
| Handles Duplicate Prices | Yes | Yes |
| Preserves Original Input | Yes | Yes |
| Implementation Difficulty | Lower | Higher |
| Asymptotic Efficiency | Lower | Optimal |
| Scalability | Lower | Better |

The sorting-based solution is straightforward and readable.

However, the optimized solution demonstrates how tracking only the required values eliminates unnecessary work.

---

## Understanding Runtime vs. Theoretical Complexity

An interesting observation during this problem was that the sorting-based implementation recorded a runtime of 0 ms, while the theoretically more efficient linear-time implementation recorded a runtime of 2 ms.

This demonstrates that a better asymptotic complexity does not guarantee a lower measured runtime for every input size.

### 1. Small Input Constraints

The maximum input length is only 100.

At this scale, the difference between linear and linearithmic growth may be outweighed by implementation overhead and constant factors.

### 2. Python's Optimized Sorting Implementation

CPython implements its built-in sorting operations in optimized native code.

The manual two-minimum tracking approach performs its loop, comparisons, indexing, and assignments through Python execution.

Consequently, the built-in sorting operation can sometimes complete faster for small inputs.

### 3. Constant Factors

Big-O notation describes how computational requirements grow as the input size increases.

It does not directly account for:

- Interpreter overhead.
- Individual instruction costs.
- Function implementation details.
- Hardware performance.
- Timing precision.

Therefore, an O(n log n) implementation may outperform an O(n) implementation for particular input sizes.

### 4. Theoretical Growth Comparison

The following table illustrates the mathematical growth of `n` and `n log₂ n`.

| Input Size | Linear Growth | Linearithmic Growth |
|---:|---:|---:|
| 10 | 10 | 33 |
| 100 | 100 | 664 |
| 1,000 | 1,000 | 9,966 |
| 10,000 | 10,000 | 132,877 |
| 100,000 | 100,000 | 1,660,964 |

These values represent illustrative growth functions, not exact instruction counts or measured execution times.

Larger input sizes are included to demonstrate theoretical scalability beyond the constraints of this problem.

### 5. Runtime Measurement Variability

LeetCode's execution measurements may fluctuate across submissions due to execution environment differences and timing precision.

Even identical implementations can report different runtimes.

A displayed runtime of 0 ms does not mean that the algorithm executes instantaneously.

### 6. Evaluating Algorithm Quality

The sorting-based approach recorded a better runtime in the observed submissions, but the two-minimum tracking algorithm still provides:

- Better asymptotic time complexity.
- Constant auxiliary space.
- No unnecessary sorting.
- Better theoretical scalability.

The exact reason for the measured runtime difference cannot be established from individual submission results alone.

Both practical performance and theoretical complexity are important, but runtime percentiles should not be treated as the sole measure of algorithm quality.

---

## LeetCode Submission Results

### Optimized Two-Minimum Tracking Solution

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 2003 / 2003 |
| Runtime | 2 ms |
| Runtime Beats | 68.83% |
| Memory Usage | 19.06 MB |
| Memory Beats | 80.15% |
| Programming Language | Python 3 |
| Submission Date | December 9, 2026 |
| Submission Time | 22:59 |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |

### Sorting-Based Solution

| Metric | Result |
|---|---|
| Reported Runtime | 0 ms |
| Time Complexity | O(n log n) |
| Auxiliary Space Complexity | O(n) |

The sorting-based runtime was observed during practice. Its full submission metrics were not recorded here.

### Final Performance Comparison

| Approach | Runtime | Time Complexity | Auxiliary Space |
|---|---:|---|---|
| Sorting | 0 ms | O(n log n) | O(n) |
| Two-Minimum Tracking | 2 ms | O(n) | O(1) |

The optimized implementation successfully passed all 2003 official test cases.

---

## Key Learnings

### Python Fundamentals

- Using `sorted()` to create a sorted copy of a list.
- Understanding zero-based indexing.
- Using `if` and `elif` for mutually exclusive updates.
- Understanding augmented assignment with `-=`.
- Recognizing the importance of assignment order.
- Safely accessing the first two elements using input constraints.

### Array Problem Solving

- Finding the smallest element.
- Finding the second-smallest element.
- Tracking multiple values simultaneously.
- Updating extreme values during traversal.
- Handling duplicate minimum values.
- Distinguishing between equal values and identical array positions.

### Debugging and Edge-Case Handling

- Testing minimum-length arrays.
- Identifying incorrect initialization.
- Avoiding the accidental reuse of the same element.
- Recognizing missing conditional branches.
- Dry-running variable updates.
- Testing sorted and reverse-sorted arrays.
- Handling exact-budget and insufficient-budget conditions.

### Algorithmic Thinking

- Establishing a straightforward solution before optimizing.
- Identifying which information is actually required.
- Avoiding unnecessary sorting.
- Maintaining multiple extreme values efficiently.
- Applying greedy selection.
- Understanding loop invariants.
- Developing linear-time algorithms from sorting-based approaches.

### Complexity Analysis

- Understanding O(n log n) sorting complexity.
- Reducing time complexity to O(n).
- Reducing auxiliary space to O(1).
- Recognizing optimal asymptotic complexity.
- Understanding constant factors.
- Distinguishing theoretical complexity from measured runtime.
- Evaluating scalability independently of runtime percentiles.

---

## Reusable Problem-Solving Pattern

This problem introduces the two-extreme-value tracking pattern.

The same general technique can be adapted to problems involving:

- Finding the two smallest elements.
- Finding the two largest elements.
- Finding the second-smallest or second-largest value.
- Tracking multiple extreme values.
- Calculating products of selected extreme values.
- Selecting the cheapest or most expensive items.
- Avoiding unnecessary full-array sorting.

However, the update conditions must be adjusted depending on whether duplicate values are allowed and whether the problem requires distinct values or distinct array positions.

---

## Related Problems

| Problem | Related Concept |
|---|---|
| #414 — Third Maximum Number | Multiple Extreme Value Tracking |
| #1464 — Maximum Product of Two Elements in an Array | Two Maximum Values |
| #1913 — Maximum Product Difference Between Two Pairs | Minimum and Maximum Pair Selection |
| #747 — Largest Number At Least Twice of Others | Maximum Value Tracking |
| #2974 — Minimum Number Game | Minimum Element Selection |
| #2733 — Neither Minimum nor Maximum | Extreme Value Elimination |
| #2148 — Count Elements With Strictly Smaller and Greater Elements | Minimum and Maximum Tracking |
| #121 — Best Time to Buy and Sell Stock | Running Minimum Tracking |

---

## Learning Roadmap

**Major Topic:** Arrays  
**Subtopic:** Maximum and Minimum Tracking  
**Pattern:** Two-Minimum Tracking  
**Supporting Concepts:** Sorting, Greedy Selection, Conditional Updates, Loop Invariants  
**Difficulty:** Easy

This problem strengthens the ability to maintain multiple tracking variables during a single array traversal.

It also demonstrates how a sorting-based algorithm can be transformed into an optimal linear-time solution by identifying the exact information required.

---

## Personal Reflection

My initial approach was to sort the array and select its first two elements.

This produced a concise and correct solution with O(n log n) time complexity.

However, I wanted to improve the theoretical efficiency by finding the two minimum values without sorting the entire array.

During implementation, I initially made mistakes involving the initialization of the two minimum variables and the condition required to update the second minimum.

Initializing both variables with the first element caused the algorithm to potentially select the same chocolate twice. Additionally, updating the second minimum only when a new first minimum appeared caused some valid candidates to be ignored.

Through testing and dry runs, I identified these problems and corrected both the initialization and update conditions.

The final implementation successfully tracked the two smallest prices using a single traversal and constant auxiliary space.

Another important observation was that the sorting-based solution recorded a faster runtime than the optimized linear-time solution.

This reinforced my understanding that theoretical complexity describes scalability, whereas measured runtime depends on input size, implementation details, constant factors, and the execution environment.

The most valuable outcome was learning how to transform a straightforward working solution into a more efficient algorithm while maintaining correctness.

---

## Conclusion

The Buy Two Chocolates problem can be solved efficiently by selecting the two cheapest chocolates and checking whether their combined cost is affordable.

The sorting-based approach provides a simple solution with O(n log n) time complexity.

The optimized two-minimum tracking approach eliminates unnecessary sorting and achieves optimal O(n) time complexity with O(1) auxiliary space.

### Final Results

- **Initial Time Complexity:** O(n log n)
- **Optimized Time Complexity:** O(n)
- **Initial Auxiliary Space:** O(n)
- **Optimized Auxiliary Space:** O(1)
- **Optimized Runtime:** 2 ms
- **Runtime Beats:** 68.83%
- **Memory Usage:** 19.06 MB
- **Memory Beats:** 80.15%
- **Submission Status:** Accepted
- **Official Test Cases Passed:** 2003 / 2003
- **Additional Validation:** 54,560 input and budget combinations passed

**Optimization is not simply about achieving a faster recorded runtime. It is about eliminating unnecessary operations, improving scalability, and designing algorithms that use computational resources efficiently.**