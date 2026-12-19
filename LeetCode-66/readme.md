# LeetCode 66 — Plus One

## Problem Information

| Details | Information |
|---|---|
| Problem Number | 66 |
| Difficulty | Easy |
| Language | Python |
| Topics | Arrays, Math, Digit Manipulation |
| Initial Approach | String and Integer Conversion |
| Optimized Approach | Carry Propagation |
| Status | Accepted |
| Date Solved | December 19, 2026 |
| Problem Link | [Plus One](https://leetcode.com/problems/plus-one/) |

## Problem Statement

Given a large integer represented as an array of digits, increment the integer by one and return the resulting array of digits.

The digits are ordered from the most significant digit to the least significant digit.

The integer does not contain any leading zeros.

## Examples

### Example 1

```python
Input: digits = [1,2,3]
Output: [1,2,4]
```

Explanation: 123 + 1 = 124.

### Example 2

```python
Input: digits = [4,3,2,1]
Output: [4,3,2,2]
```

Explanation: 4321 + 1 = 4322.

### Example 3

```python
Input: digits = [9,9]
Output: [1,0,0]
```

Explanation: 99 + 1 = 100.

## Constraints

- `1 <= digits.length <= 100`
- `0 <= digits[i] <= 9`
- The array does not contain leading zeros.

---

## Approach 1 — String and Integer Conversion

### Initial Thought Process

My initial idea was to convert the entire array of digits into a single integer, increment it by one and convert the resulting integer back into an array.

Since Python supports arbitrary-precision integers, I recognized that even a large integer represented by the input array could be handled directly under the given constraints.

I decided to concatenate each digit into a string and then convert the completed string into an integer.

After incrementing the integer, I converted it back into a string and extracted each digit individually.

I developed this approach independently, and the initial implementation was logically correct on my first attempt.

## Algorithm

1. Initialize an empty string `num`.
2. Initialize an empty result list `res`.
3. Traverse each digit in the input array.
4. Convert each digit into a string and concatenate it with `num`.
5. Convert the completed string into an integer.
6. Increment the integer by one.
7. Convert the resulting integer back into a string.
8. Traverse each character and convert it into an integer.
9. Append each integer to the result list.
10. Return the result list.

## Initial Python Solution

```python
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = ""
        res = []

        for i in digits:
            num += str(i)

        val = int(num) + 1

        for i in str(val):
            res.append(int(i))

        return res
```

## Variables Used

| Variable | Purpose |
|---|---|
| `digits` | Original array of digits |
| `num` | String representation of the original integer |
| `val` | Integer after incrementing by one |
| `res` | Resulting array of digits |
| `i` | Current digit or character |

---

## Dry Run — Initial Approach

### Input

```python
digits = [1,2,3]
```

### Initialization

```python
num = ""
res = []
```

### Phase 1 — Constructing the Integer String

#### Iteration 1

```python
i = 1
num += str(i)
```

Convert `1` into a string:

```text
num = "" + "1"
num = "1"
```

#### Iteration 2

```python
i = 2
num += str(i)
```

```text
num = "1" + "2"
num = "12"
```

#### Iteration 3

```python
i = 3
num += str(i)
```

```text
num = "12" + "3"
num = "123"
```

### Phase 1 Execution Table

| Iteration | Current Digit | `num` Before | Operation | `num` After |
|---:|---:|---|---|---|
| 1 | 1 | `""` | Append `"1"` | `"1"` |
| 2 | 2 | `"1"` | Append `"2"` | `"12"` |
| 3 | 3 | `"12"` | Append `"3"` | `"123"` |

### Phase 2 — Incrementing the Integer

Execute:

```python
val = int(num) + 1
```

Substitute the value:

```text
val = int("123") + 1
val = 123 + 1
val = 124
```

### Phase 3 — Reconstructing the Digit Array

Execute:

```python
for i in str(val):
    res.append(int(i))
```

The string representation of `val` is:

```python
"124"
```

#### Iteration 1

```python
i = "1"
res.append(int(i))
```

Result:

```python
res = [1]
```

#### Iteration 2

```python
i = "2"
res.append(int(i))
```

Result:

```python
res = [1,2]
```

#### Iteration 3

```python
i = "4"
res.append(int(i))
```

Result:

```python
res = [1,2,4]
```

### Final Output

```python
[1,2,4]
```

## Complete Transformation

```text
[1, 2, 3]
     |
     | Convert digits to string
     v
   "123"
     |
     | Convert to integer
     v
    123
     |
     | Add one
     v
    124
     |
     | Convert to string
     v
   "124"
     |
     | Extract individual digits
     v
[1, 2, 4]
```

## Additional Dry Run — All Digits Are Nine

### Input

```python
digits = [9,9,9]
```

| Stage | Value |
|---|---|
| Initial array | `[9,9,9]` |
| String construction | `"999"` |
| Integer conversion | `999` |
| Increment | `1000` |
| String conversion | `"1000"` |
| Result construction | `[1,0,0,0]` |

The approach automatically handles an increase in the number of digits.

---

## Complexity Analysis — Initial Approach

Let `n` represent the number of input digits.

### Time Complexity

Initially, I considered the time complexity to be O(n) because the implementation contains two consecutive loops.

However, I had not considered the cost of string concatenation and large integer conversions.

Python strings are immutable. Repeated concatenation can require copying the existing string into newly allocated storage.

In the worst case, the total copying work becomes:

```text
1 + 2 + 3 + ... + n

= n(n + 1) / 2

= O(n²)
```

Additionally, converting a large decimal string into an integer and converting it back into a string cannot generally be treated as constant-time operations.

Although Python may optimize some string concatenations, linear time is not guaranteed for this complete approach.

**Worst-Case Time Complexity: O(n²)** under a conventional quadratic analysis of these conversions and concatenations.

### Space Complexity

The implementation creates:

- A string containing the original digits.
- A large integer representing the input value.
- A string representing the incremented integer.
- A result list containing the final digits.

Their storage requirements grow with the input length.

**Auxiliary Space Complexity: O(n)**

## Limitations of the Initial Approach

- Requires multiple data type conversions.
- Creates additional strings and a result list.
- Does not take advantage of the existing digit representation.
- Performs unnecessary processing when only the final digit needs to change.
- Depends on support for sufficiently large integers.
- Has higher computational overhead than direct digit manipulation.

Although the initial solution is correct, the problem can be solved more efficiently using carry propagation.

---

## Approach 2 — Optimized Carry Propagation

### Understanding the Logic

Instead of converting the entire array into an integer, the optimized approach performs addition directly on the individual digits.

This follows the same process used in manual arithmetic.

Consider:

```text
  1299
+    1
------
  1300
```

Starting from the rightmost digit:

- If the digit is less than nine, increment it and stop.
- If the digit is nine, replace it with zero and carry the increment towards the left.
- If every digit is nine, an additional leading digit is required.

For example:

```python
digits = [1,2,9,9]
```

The transformation becomes:

```text
[1,2,9,9]
[1,2,9,0]
[1,2,0,0]
[1,3,0,0]
```

This avoids all string and large integer conversions.

I explored this optimized approach with guidance after completing my original solution independently.

## Algorithm

1. Traverse the array backwards, beginning at the last index.
2. Check whether the current digit is less than nine.
3. If the condition is true:
   - Increment the current digit by one.
   - Return the modified array immediately.
4. Otherwise, replace the current digit with zero.
5. Continue towards the previous digit.
6. If the loop finishes without returning, all original digits were nine.
7. Return a new array containing a leading one followed by the modified zeros.

## Optimized Python Solution

```python
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits

            digits[i] = 0

        return [1] + digits
```

---

## Understanding the Optimized Implementation

### Reverse Traversal

```python
for i in range(len(digits) - 1, -1, -1):
```

The three arguments represent:

| Argument | Meaning |
|---|---|
| `len(digits) - 1` | Start at the last index |
| `-1` | Stop before index -1 |
| `-1` | Move backwards by one position |

For an array containing four elements:

```python
range(3, -1, -1)
```

The generated indices are:

```text
3 → 2 → 1 → 0
```

### Case 1 — Digit Is Less Than Nine

```python
if digits[i] < 9:
    digits[i] += 1
    return digits
```

If the digit is between zero and eight, incrementing it does not generate another carry.

The remaining digits do not need to be modified.

Therefore, the function returns immediately.

### Case 2 — Digit Is Nine

```python
digits[i] = 0
```

Adding one to nine produces ten.

The current digit becomes zero, and the carry must move towards the previous digit.

The next loop iteration handles that carry.

### Case 3 — Every Digit Is Nine

```python
return [1] + digits
```

If the loop finishes without returning, every original digit was nine and has now been converted into zero.

A leading one is required to represent the incremented integer.

For example:

```text
999 + 1 = 1000
```

```python
[0,0,0]
```

Adding the leading digit produces:

```python
[1,0,0,0]
```

---

## Complete Dry Run — Optimized Approach

### Example 1 — No Carry Required

```python
digits = [1,2,3]
```

The array length is three.

The loop begins at:

```python
i = 2
```

Evaluate the condition:

```text
digits[i] < 9
digits[2] < 9
3 < 9
True
```

Execute:

```python
digits[i] += 1
```

Substitute the index:

```text
digits[2] = 3 + 1
digits[2] = 4
```

The array becomes:

```python
[1,2,4]
```

Execute:

```python
return digits
```

The function terminates immediately.

The remaining two digits are not examined.

### Final Output

```python
[1,2,4]
```

---

## Example 2 — Multiple Carry Operations

### Input

```python
digits = [1,2,9,9]
```

### Initialization

```text
Index:   0   1   2   3
Array:  [1,  2,  9,  9]
                     ^
                     i
```

The loop traverses:

```python
range(3, -1, -1)
```

### Iteration 1

```python
i = 3
digits = [1,2,9,9]
```

Evaluate the condition:

```text
digits[i] < 9
digits[3] < 9
9 < 9
False
```

The `if` block is skipped.

Execute:

```python
digits[i] = 0
```

Substitute the index:

```python
digits[3] = 0
```

Array after iteration:

```python
[1,2,9,0]
```

The carry continues towards index two.

### Iteration 2

```python
i = 2
digits = [1,2,9,0]
```

Evaluate the condition:

```text
digits[i] < 9
digits[2] < 9
9 < 9
False
```

The `if` block is skipped.

Execute:

```python
digits[2] = 0
```

Array after iteration:

```python
[1,2,0,0]
```

The carry continues towards index one.

### Iteration 3

```python
i = 1
digits = [1,2,0,0]
```

Evaluate the condition:

```text
digits[i] < 9
digits[1] < 9
2 < 9
True
```

Execute:

```python
digits[i] += 1
```

Substitute the index:

```text
digits[1] = 2 + 1
digits[1] = 3
```

The array becomes:

```python
[1,3,0,0]
```

Execute:

```python
return digits
```

The function terminates.

Index zero is not examined because no further carry is required.

### Final Output

```python
[1,3,0,0]
```

## Complete Execution Table

| Iteration | `i` | Current Digit | Condition | Operation | Array After |
|---:|---:|---:|---|---|---|
| 1 | 3 | 9 | `9 < 9` False | Replace with zero | `[1,2,9,0]` |
| 2 | 2 | 9 | `9 < 9` False | Replace with zero | `[1,2,0,0]` |
| 3 | 1 | 2 | `2 < 9` True | Increment and return | `[1,3,0,0]` |

---

## Example 3 — All Digits Are Nine

### Input

```python
digits = [9,9,9]
```

### Iteration 1

```python
i = 2
```

Condition:

```text
9 < 9 → False
```

Execute:

```python
digits[2] = 0
```

Result:

```python
[9,9,0]
```

### Iteration 2

```python
i = 1
```

Condition:

```text
9 < 9 → False
```

Execute:

```python
digits[1] = 0
```

Result:

```python
[9,0,0]
```

### Iteration 3

```python
i = 0
```

Condition:

```text
9 < 9 → False
```

Execute:

```python
digits[0] = 0
```

Result:

```python
[0,0,0]
```

### Loop Termination

All indices have been processed.

No digit was less than nine, so the function did not return inside the loop.

Execute:

```python
return [1] + digits
```

Substitute the modified array:

```python
return [1] + [0,0,0]
```

### Final Output

```python
[1,0,0,0]
```

## Complete Execution Table

| Iteration | `i` | Current Digit | Condition | Array After |
|---:|---:|---:|---|---|
| 1 | 2 | 9 | False | `[9,9,0]` |
| 2 | 1 | 9 | False | `[9,0,0]` |
| 3 | 0 | 9 | False | `[0,0,0]` |
| End | — | — | Loop completed | `[1,0,0,0]` |

---

## Visual Representation of Carry Propagation

```text
Initial array:

[1, 2, 9, 9]
          +1
           |
           v

[1, 2, 9, 0]
       +1
        |
        v

[1, 2, 0, 0]
    +1
     |
     v

[1, 3, 0, 0]

No further carry required.
Return the array.
```

## Why Early Return Works

When a digit is less than nine, adding one cannot produce a value greater than nine.

Therefore, the carry is completely resolved at that position.

All digits towards the left remain unchanged.

For example:

```python
digits = [8,7,6,5]
```

Only the last digit needs to change.

```python
[8,7,6,6]
```

There is no reason to process the other three digits.

This gives the optimized implementation constant-time best-case performance.

---

## Correctness of the Optimized Algorithm

### Initialization

The algorithm starts from the least significant digit because adding one affects the rightmost digit first.

### Carry Propagation

Whenever the current digit is nine, adding one produces a zero at that position and a carry of one towards the left.

Setting the digit to zero and continuing the reverse traversal correctly represents this operation.

### Resolving the Carry

When a digit less than nine is encountered, incrementing it by one resolves the carry.

All previously processed trailing nines have already been converted to zeros.

The digits before the current position remain unchanged.

Therefore, returning the array produces the correct incremented number.

### Handling an Additional Digit

If every original digit is nine, the carry propagates beyond the most significant digit.

The algorithm converts all original digits into zeros and adds a leading one.

This correctly handles an increase in the number of digits.

### Conclusion

Both cases produce the correct decimal representation of the original integer plus one.

Therefore, the optimized algorithm is correct.

---

## Complexity Analysis — Optimized Approach

Let `n` represent the number of input digits.

### Best-Case Time Complexity

If the last digit is less than nine, the algorithm increments it and immediately returns.

```python
digits = [1,2,3]
```

Only one iteration is required.

**Best-Case Time Complexity: O(1)**

### Worst-Case Time Complexity

When every digit is nine, the algorithm must traverse the entire array.

```python
digits = [9,9,9,9]
```

The loop performs `n` iterations.

Creating the new result using:

```python
return [1] + digits
```

also requires O(n) time.

Therefore:

```text
T(n) = O(n) + O(n)
     = O(n)
```

**Worst-Case Time Complexity: O(n)**

### Space Complexity

The reverse traversal uses only a fixed number of additional variables.

For inputs where the carry is resolved inside the existing array, no additional array is required.

However, when all digits are nine, the expression:

```python
[1] + digits
```

creates a new output list containing `n + 1` elements.

Therefore:

- **Auxiliary space excluding the returned output:** O(1)
- **Worst-case additional allocation including the new output:** O(n)

### Complexity Summary

| Case | Time Complexity | Auxiliary Space Excluding Output |
|---|---|---|
| Best Case | O(1) | O(1) |
| Worst Case | O(n) | O(1) |

## Optimality

The optimized approach achieves optimal worst-case time complexity because an input containing only nines requires every digit to change.

It also avoids unnecessary conversions and returns early whenever the carry is resolved.

---

## Edge Cases

| Input | Expected Output | Scenario |
|---|---|---|
| `[0]` | `[1]` | Zero |
| `[1]` | `[2]` | Single digit |
| `[8]` | `[9]` | Increment without carry |
| `[9]` | `[1,0]` | Single-digit overflow |
| `[1,2,3]` | `[1,2,4]` | No carry required |
| `[1,2,9]` | `[1,3,0]` | Single carry |
| `[1,2,9,9]` | `[1,3,0,0]` | Multiple carries |
| `[9,9,9]` | `[1,0,0,0]` | All digits are nine |
| `[1,0,0]` | `[1,0,1]` | Contains zeros |
| `[9,0,9]` | `[9,1,0]` | Carry stops before leading digit |
| `[9,8,9]` | `[9,9,0]` | Carry resolved by incrementing eight |
| `[8,9,9]` | `[9,0,0]` | Carry reaches first digit |
| 100 occurrences of `9` | `1` followed by 100 zeros | Maximum-length input with overflow |

---

## Submission Results — Optimized Approach

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 115/115 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 19.02 MB |
| Memory Beats | 81.10% |
| Language | Python 3 |
| Best-Case Time Complexity | O(1) |
| Worst-Case Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1), excluding output |
| Submission Date | December 19, 2026 |
| Submission Time | 10:24 PM |

## Performance Analysis

The optimized implementation achieved a recorded runtime of 0 ms and memory usage of 19.02 MB.

The implementation avoids converting the entire array into a large integer and reconstructing the result through strings.

Early termination also improves performance when the input contains few or no trailing nines.

The reported 0 ms runtime reflects LeetCode's measurement resolution rather than literally zero execution time.

Runtime and memory measurements may vary between submissions.

The submission statistics above belong to the optimized implementation. Submission performance metrics for my initial approach were not recorded here.

---

## Comparison of Both Approaches

| Feature | Initial Approach | Optimized Approach |
|---|---|---|
| Technique | String and integer conversion | Carry propagation |
| Worst-Case Time | O(n²) | O(n) |
| Best-Case Time | At least O(n) | O(1) |
| Auxiliary Space | O(n) | O(1), excluding output |
| String Conversion | Required | Not required |
| Large Integer Conversion | Required | Not required |
| Traversal Direction | Forward | Backward |
| Early Termination | No | Yes |
| Original Array Modification | No | Yes |
| Independent Development | Yes | Guided optimization |

## Why the Optimized Approach Is Better

The initial approach treats the entire digit array as one large integer.

The optimized approach works directly with the representation provided by the problem.

Instead of reconstructing every digit, it modifies only the digits affected by carry propagation.

This reduces computational overhead and avoids unnecessary intermediate data structures.

It also provides a more transferable solution for programming languages where integer sizes are limited.

---

## Mistakes and Corrections

### 1. Underestimating String Concatenation Complexity

I initially identified the time complexity as O(n) because the implementation contains two consecutive loops.

However, the operations inside those loops are not necessarily constant-time in aggregate.

Repeated string concatenation can involve copying existing characters, and large integer conversions also contribute computational overhead.

This helped me understand that complexity analysis must include the cost of built-in operations.

### 2. Performing Unnecessary Conversions

My initial implementation used the following conversion sequence:

```text
List → String → Integer → String → List
```

Although this produces the correct output, every conversion introduces additional work.

The optimized approach eliminates these conversions.

### 3. Missing an Early Termination Opportunity

My original implementation processes every digit, even when the last digit is less than nine.

The optimized solution returns immediately after resolving the carry.

This allows the best-case time complexity to improve to O(1).

---

## Comparison With Previously Solved Problems

| Problem | Main Concept |
|---|---|
| #9 — Palindrome Number | Mathematical digit manipulation |
| #1323 — Maximum 69 Number | Digit conversion and modification |
| #1342 — Number of Steps to Reduce a Number to Zero | Mathematical operations |
| #1295 — Find Numbers with Even Number of Digits | Digit counting |
| #1299 — Replace Elements with Greatest Element on Right Side | Reverse traversal |
| #905 — Sort Array By Parity | In-place modification |
| #66 — Plus One | Reverse traversal and carry propagation |

This problem combines digit manipulation, reverse traversal, in-place modification and early termination.

## Concepts Used

### String Concatenation

```python
num += str(i)
```

Constructing a string representation from individual digits.

### Type Conversion

```python
val = int(num) + 1
```

Converting between strings and integers.

### Reverse Traversal

```python
range(len(digits) - 1, -1, -1)
```

Processing elements from the end of the array towards the beginning.

### Carry Propagation

Transferring an increment towards the next more significant digit whenever the current digit is nine.

### In-Place Modification

```python
digits[i] += 1
```

Updating the original digit array directly.

### Early Termination

```python
return digits
```

Stopping execution as soon as the carry has been resolved.

### Handling Overflow

```python
return [1] + digits
```

Creating an additional leading digit when the original array cannot represent the incremented integer using its existing length.

## Key Learnings

- Independently converting an array of digits into an integer and reconstructing the result.
- Understanding the limitations of repeated string concatenation.
- Including built-in operations in complexity analysis.
- Understanding manual addition through carry propagation.
- Traversing arrays in reverse order.
- Recognizing opportunities for early termination.
- Modifying digits directly instead of converting the entire integer.
- Handling an increase in the number of digits.
- Distinguishing auxiliary space from output allocation.
- Comparing a correct straightforward solution with an optimized algorithm.
- Improving worst-case time complexity from quadratic to linear.
- Achieving constant-time best-case performance.

## Personal Takeaway

I initially solved this problem independently by converting the digit array into an integer, incrementing it and reconstructing the result.

My original implementation was logically correct on the first attempt, but I underestimated the time complexity because I did not account for the cost of string concatenation and large integer conversions.

After exploring optimization with guidance, I learned how carry propagation can solve the problem directly using the original digit representation.

The optimized solution processes only the necessary digits and avoids unnecessary conversions.

This problem helped me understand that a correct solution is not always the most efficient solution. Analyzing the operations involved and recognizing mathematical patterns can lead to significant improvements.

I plan to revisit the carry propagation approach independently to reinforce my understanding.

## Conclusion

I completed Plus One using two different approaches:

- String and integer conversion.
- Optimized carry propagation.

My initial approach was independently developed, while the optimized implementation was studied with guidance.

The final optimized solution achieved:

- **Best-Case Time Complexity:** O(1)
- **Worst-Case Time Complexity:** O(n)
- **Auxiliary Space Complexity:** O(1), excluding output
- **Test Cases Passed:** 115/115
- **Runtime:** 0 ms
- **Submission Status:** Accepted

This problem strengthened my understanding of digit manipulation, reverse traversal, carry propagation, early termination and algorithm optimization.