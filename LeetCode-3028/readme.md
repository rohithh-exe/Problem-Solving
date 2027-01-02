# LeetCode 3028 — Ant on the Boundary

## Problem Information

| Field | Details |
| :--- | :--- |
| **Problem ID** | 3028 |
| **Problem Name** | Ant on the Boundary |
| **Difficulty** | Easy |
| **Language** | Python 3 |
| **Topic / Pattern** | Arrays — Prefix Sum & Running Sum |
| **Status** | Accepted |
| **Date** | January 2, 2027 |
| **Official Link** | [LeetCode 3028 — Ant on the Boundary](https://leetcode.com/problems/ant-on-the-boundary/) |

---

## Problem Statement

An ant starts at position `0` on a boundary and moves step by step according to an array of non-zero integers `nums`. Positive values move right (`+nums[i]`) and negative values move left (`nums[i]`). After each move, I need to count how many times the ant lands back on position `0`.

---

## Examples

### Example 1
* **Input:** `nums = [2, 3, -5]`
* **Output:** `1`
* **Explanation:** The running positions are `2`, `5`, and `0`. It returns to `0` once.

### Example 2
* **Input:** `nums = [3, 2, -3, -4]`
* **Output:** `0`
* **Explanation:** The running positions are `3`, `5`, `2`, and `-2`. It never lands on `0` after a move.

---

## Initial Approach (Local Testing Version)

I first tested the running-sum counter locally with `print(count)`:

```python
nums = [3, 2, -3, -4]
count = 0
tot = 0
for i in range(len(nums)):
    tot += nums[i]
    if tot == 0:
        count += 1
print(count)
```

### Conversion to LeetCode Format
The logic passed on the first attempt. For LeetCode, I wrapped it inside `class Solution:` and `def returnToBoundaryCount(self, nums: list[int]) -> int:`, returning `count` instead of printing.

---

## Final Accepted Python Code

```python
class Solution:
    def returnToBoundaryCount(self, nums: list[int]) -> int:
        count = 0
        tot = 0
        for i in range(len(nums)):
            tot += nums[i]
            if tot == 0:
                count += 1
        return count
```

---

## Variable Explanations

| Variable | Purpose |
| :--- | :--- |
| `count` | Counts how many times the ant returns to position `0` after a move. |
| `tot` | Tracks the running sum (current position relative to the boundary `0`). |
| `i` | Index used to iterate through `nums`. |

---

## Step-by-Step Algorithm

1. Initialize `count = 0` and `tot = 0`.
2. For each index `i` from `0` to `len(nums) - 1`:
   * Add `nums[i]` to `tot`.
   * If `tot == 0`, increment `count` by `1`.
3. Return `count`.

---

## Complete Dry Run (`nums = [3, 2, -3, -4]`)

| Step (`i`) | `nums[i]` | `tot` (after move) | `tot == 0`? | `count` |
| :---: | :---: | :---: | :---: | :---: |
| 0 | 3 | 3 | No | 0 |
| 1 | 2 | 5 | No | 0 |
| 2 | -3 | 2 | No | 0 |
| 3 | -4 | -2 | No | 0 |

**Returned Output:** `0`

---

## Why This Solution Works

Because every move is added directly to `tot`, `tot` always equals the ant's exact position after completing step `i`. Checking `tot == 0` right after the addition counts only boundary landings after a move, ignoring crossings that happen mid-step.

---

## Complexity Analysis

* **Time Complexity:** $O(n)$ — Single pass over all `n` elements of `nums`.
* **Auxiliary Space Complexity:** $O(1)$ — Only integer accumulators (`count`, `tot`, `i`) are used.

---

## Edge Cases

| Input (`nums`) | Behavior | Output |
| :---: | :--- | :---: |
| `[2, 3, -5]` | Hits `0` at the final step. | `1` |
| `[3, 2, -3, -4]` | Crosses `0` between steps, never lands on `0` after a move. | `0` |

---

## Alternative / Reference Comparison

* **Direct element iteration (`for x in nums:` — not submitted):** Same $O(n)$ time and $O(1)$ space as my accepted code; avoids repeated index lookups (`nums[i]`), which can give a minor constant-factor difference on some runs.

---

## LeetCode Submission Statistics

| Metric | Value |
| :--- | :--- |
| **Status** | Accepted (641 / 641 testcases passed) |
| **Runtime** | 57 ms (Beats 28.14%) |
| **Memory** | 19.46 MB (Beats 15.83%) |
| **Submitted** | Jan 02, 2027 14:11 |

---

## Problem-Solving Attribution

* **Independent with minor syntax/format assistance:** Independently derived and implemented the running-sum boundary counter; only converted local `print` to LeetCode's method signature and `return`.

---

## Concepts Practised & Related Problems

### Concepts Practised
* Running sum / prefix accumulation
* State-zero boundary detection

### Related Problems
* LeetCode 1732 — Find the Highest Altitude
* LeetCode 1480 — Running Sum of 1D Array

---

## Personal Learning & Conclusion

A clean confirmation that running-sum tracking works without extra arrays, and a good reminder that minor runtime differences between similar submissions are mostly constant-factor/runner variance rather than a different algorithm.
