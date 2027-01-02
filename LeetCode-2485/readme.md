# LeetCode 2485 — Find the Pivot Integer

## Problem Information

| Field | Details |
| :--- | :--- |
| **Problem ID** | 2485 |
| **Problem Name** | Find the Pivot Integer |
| **Difficulty** | Easy |
| **Language** | Python 3 |
| **Topic / Pattern** | Arrays / Math — Prefix Sum & Running Sum (Left/Right Sum Balancing) |
| **Status** | Accepted |
| **Date** | January 2, 2027 |
| **Official Link** | [LeetCode 2485 — Find the Pivot Integer](https://leetcode.com/problems/find-the-pivot-integer/) |

---

## Problem Statement

Given a positive integer `n`, I need to find the **pivot integer** `x` between `1` and `n` such that:

* The sum of all integers from `1` to `x` (inclusive) equals the sum of all integers from `x` to `n` (inclusive).

If such an integer exists, I return `x`. Otherwise, I return `-1`. The problem guarantees there is at most one pivot integer for any given input.

---

## Examples

### Example 1
* **Input:** `n = 8`
* **Output:** `6`
* **Explanation:** `1 + 2 + 3 + 4 + 5 + 6 = 21` and `6 + 7 + 8 = 21`. Since both inclusive sums are equal, `6` is the pivot integer.

### Example 2
* **Input:** `n = 1`
* **Output:** `1`
* **Explanation:** `1` is the only integer in the range, so both the left sum (`1`) and right sum (`1`) equal `1`.

### Example 3
* **Input:** `n = 4`
* **Output:** `-1`
* **Explanation:** There is no integer `x` between `1` and `4` where the sum from `1` to `x` equals the sum from `x` to `4`.

---

## Initial Approach (Local Testing Version)

I first solved and tested the problem locally using `print()` with `n = 8`:

```python
n = 8
total = 0
left = 0
pivot = -1
for i in range(1, n + 1):
    total += i
for i in range(1, n + 1):
    left += i
    if left == total:
        pivot = i
    total -= i
print(pivot)
```

### Conversion to LeetCode Format
My algorithmic logic passed on the first attempt with no logical bugs. The only change required for LeetCode was wrapping the logic inside `class Solution:` and `def pivotInteger(self, n: int) -> int:`, and replacing `print(pivot)` with `return pivot`.

---

## Final Accepted Python Code

```python
class Solution:
    def pivotInteger(self, n: int) -> int:
        total = 0
        left = 0
        pivot = -1
        for i in range(1, n + 1):
            total += i
        for i in range(1, n + 1):
            left += i
            if left == total:
                pivot = i
            total -= i
        return pivot
```

---

## Variable Explanations

| Variable | Purpose |
| :--- | :--- |
| `total` | First accumulates the total sum from `1` to `n`. In the second loop, it represents the inclusive right sum from `i` to `n` at the moment `left == total` is checked. |
| `left` | Tracks the inclusive running sum from `1` to `i` during the second loop. |
| `pivot` | Stores the matching pivot integer if found; initialized to `-1` so `-1` is returned when no pivot exists. |
| `i` | Current integer being processed across the range `1` to `n`. |

---

## Step-by-Step Algorithm

1. Initialize `total = 0`, `left = 0`, and `pivot = -1`.
2. Run a loop from `1` to `n` inclusive to compute the total sum (`total += i`).
3. Run a second loop from `1` to `n` inclusive:
   * Add `i` to `left` so `left` holds the inclusive sum `1..i`.
   * Check whether `left == total` (at this step, `total` still includes `i`, so it holds the inclusive sum `i..n`).
   * If they are equal, set `pivot = i`.
   * Subtract `i` from `total` so that on the next iteration it represents the inclusive sum starting from `i + 1`.
4. Return `pivot`.

---

## Complete Dry Run (`n = 8`)

After the first loop finishes: `total = 1 + 2 + 3 + 4 + 5 + 6 + 7 + 8 = 36`.

| Iteration (`i`) | `left` (after `left += i`) | `total` (at check, `i..n`) | `left == total`? | `pivot` | `total` (after `total -= i`) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 1 | 36 | No | -1 | 35 |
| 2 | 3 | 35 | No | -1 | 33 |
| 3 | 6 | 33 | No | -1 | 30 |
| 4 | 10 | 30 | No | -1 | 26 |
| 5 | 15 | 26 | No | -1 | 21 |
| 6 | 21 | 21 | **Yes** | **6** | 15 |
| 7 | 28 | 15 | No | 6 | 8 |
| 8 | 36 | 8 | No | 6 | 0 |

**Returned Output:** `6`

---

## Why This Solution Works

Unlike problems where the pivot element is excluded from both sides (such as LeetCode 724 and 1991), this problem includes `x` in **both** sums. The order of operations inside the second loop handles this cleanly:

1. `left += i` includes `i` in the left sum first.
2. At the comparison `if left == total:`, `total` has not subtracted `i` yet, so `i` is included in the right sum as well.
3. Only after the comparison does `total -= i` remove `i` to prepare for the next candidate `i + 1`.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$
  * The first loop runs `n` times to compute `total`.
  * The second loop runs `n` times to find the pivot.
  * Combined: $O(n) + O(n) = O(n)$.
* **Auxiliary Space Complexity:** $O(1)$
  * Only a fixed number of integer variables (`total`, `left`, `pivot`, `i`) are used regardless of the size of `n`.

---

## Edge Cases

| Input (`n`) | `total` | Behavior | Output |
| :---: | :---: | :--- | :---: |
| `1` | `1` | `left` becomes `1`, matches `total = 1` on the first iteration. | `1` |
| `4` | `10` | No integer `i` satisfies `left == total` (`1==10`, `3==9`, `6==7`, `10==4`). | `-1` |
| `8` | `36` | Matches at `i = 6` (`21 == 21`). | `6` |

---

## LeetCode Submission Statistics

| Metric | Value |
| :--- | :--- |
| **Status** | Accepted |
| **Runtime** | 11 ms (Beats 42.38%) |
| **Memory** | 19.55 MB (Beats 6.69%) |
| **Sample Cases Passed** | Case 1 (`n = 8` → `6`), Case 2, Case 3 |

---

## Problem-Solving Attribution

* **Independent with minor syntax/format assistance:** I independently derived and implemented the running-sum / left-right balancing logic and got the inclusive operation ordering right on my first attempt. The only adjustment made was converting the local `print(pivot)` version into LeetCode's `class Solution` / `return pivot` format.

---

## Concepts Practised & Related Problems

### Concepts Practised
* Running sum accumulation
* Inclusive left/right sum balancing (contrast with exclusive pivot checks)
* Loop ordering invariants (`add left → compare → subtract right`)

### Related Problems
* LeetCode 724 — Find Pivot Index
* LeetCode 1991 — Find the Middle Index in Array
* LeetCode 2574 — Left and Right Sum Differences

---

## Personal Learning & Conclusion

This problem reinforced the difference between **exclusive** pivot balancing (where the current element is dropped from both sides) and **inclusive** pivot balancing (where the current element belongs to both sides). Getting the ordering right independently—adding to `left`, comparing against `total`, and subtracting from `total` afterward—was a solid step forward in applying running-sum logic to a fresh problem without copying an array-indexing template.
