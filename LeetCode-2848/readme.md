# LeetCode 2848 — Points That Intersect With Cars

## 1. Problem Information

| Information | Details |
|---|---|
| Problem Number | 2848 |
| Problem Name | Points That Intersect With Cars |
| Difficulty | Easy |
| Language | Python |
| Topic | Array |
| Pattern | Interval Coverage / Set |
| Additional Concept | Hash Set, Range |
| Status | Solved |
| Date Solved | January 1, 2027 |

**Problem Link:** [Points That Intersect With Cars](https://leetcode.com/problems/points-that-intersect-with-cars/)

---

## 2. Problem Statement

You are given a 2D integer array `nums` representing cars parked on a number line.

Each car is represented by two integers:

```python
[start, end]
```

- `start` represents the starting point of the car.
- `end` represents the ending point of the car.
- Both endpoints are included.

Return the number of distinct integer points covered by at least one car.

If multiple cars cover the same point, that point must only be counted once.

### Example 1

**Input:**

```python
nums = [[3, 6], [1, 5], [4, 7]]
```

**Output:**

```text
7
```

Explanation:

The three cars cover the following points:

```text
Car 1: 3, 4, 5, 6
Car 2: 1, 2, 3, 4, 5
Car 3: 4, 5, 6, 7
```

Combining all the points and removing duplicates:

```text
1, 2, 3, 4, 5, 6, 7
```

There are seven distinct points.

### Example 2

**Input:**

```python
nums = [[1, 3], [5, 8]]
```

**Output:**

```text
7
```

The covered points are:

```text
1, 2, 3, 5, 6, 7, 8
```

There are seven distinct points.

### Constraints

- `1 <= nums.length <= 100`
- `nums[i].length == 2`
- `1 <= start <= end <= 100`

---

## 3. My Approach — Set-Based Interval Expansion

I solved this problem using a Python set.

My approach was to generate every integer point covered by each car and store those points in a set.

A set automatically maintains unique elements. Therefore, when multiple cars cover the same point, that point is stored only once.

Instead of manually checking whether a point already exists, I used Python's built-in set operations.

### Main idea

For every interval:

1. Extract its starting and ending points.
2. Generate all integer points between them, including both endpoints.
3. Convert the generated points into a set.
4. Merge those points into the main set.
5. After processing all intervals, return the number of distinct elements.

---

## 4. Python Solution

### My Original Implementation

```python
class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:

        s = set()
        for start, end in nums:
            s |= set(range(start, end+1))

        return len(s)
```

This is the implementation I used for my submission.

### Variables Used

| Variable | Purpose |
|---|---|
| `nums` | Contains the starting and ending points of all cars |
| `s` | Stores all distinct covered integer points |
| `start` | Starting point of the current car |
| `end` | Ending point of the current car |

---

## 5. Understanding the Python Concepts Used

### A. Creating an Empty Set

```python
s = set()
```

This creates an empty set.

A set stores unique elements. It does not maintain duplicate values.

Example:

```python
s = {1, 2, 3}
s.add(3)
s.add(4)

print(s)
```

Output:

```text
{1, 2, 3, 4}
```

Although `3` was added again, it appears only once.

This property is useful for the current problem because different cars may cover the same integer points.

### B. Using the `range()` Function

```python
range(start, end + 1)
```

Python's `range()` excludes its ending boundary.

For example:

```python
list(range(3, 6))
```

Output:

```text
[3, 4, 5]
```

But the problem requires the ending point to be included.

Therefore, I used:

```python
range(start, end + 1)
```

Example:

```python
list(range(3, 7))
```

Output:

```text
[3, 4, 5, 6]
```

The `+1` ensures that the ending point is included.

### C. Converting the Range into a Set

```python
set(range(start, end + 1))
```

This generates the integer points covered by one car and converts them into a set.

Example:

```python
set(range(3, 7))
```

Output:

```text
{3, 4, 5, 6}
```

### D. Understanding the `|=` Operator

```python
s |= set(range(start, end + 1))
```

The `|=` operator performs an in-place set union.

It combines the elements of the right-hand set with the existing set without retaining duplicates.

It is equivalent to:

```python
s.update(set(range(start, end + 1)))
```

Another equivalent form is:

```python
s = s.union(set(range(start, end + 1)))
```

I used `|=` to combine the points from every car into one set.

### E. Getting the Number of Unique Points

```python
return len(s)
```

The `len()` function returns the number of unique elements stored in the set.

Since the set contains every covered integer point exactly once, its length gives the answer.

---

## 6. Step-by-Step Algorithm

1. Create an empty set named `s`.
2. Traverse every interval in `nums`.
3. Extract `start` and `end` using tuple unpacking.
4. Generate all integers from `start` through `end`.
5. Convert the generated integers into a set.
6. Merge the new set with the existing set using `|=`.
7. Repeat until every interval has been processed.
8. Return the length of the final set.

---

## 7. Detailed Dry Run

### Input

```python
nums = [[3, 6], [1, 5], [4, 7]]
```

### Initial State

```python
s = set()
```

The set is initially empty.

```text
s = {}
```

### Iteration 1 — First Car

Current interval:

```python
start = 3
end = 6
```

Generate the points:

```python
set(range(3, 7))
```

Result:

```text
{3, 4, 5, 6}
```

Merge these points into `s`:

```python
s |= {3, 4, 5, 6}
```

Current set:

```text
s = {3, 4, 5, 6}
```

Number of distinct points:

```text
len(s) = 4
```

### Iteration 2 — Second Car

Current interval:

```python
start = 1
end = 5
```

Generate the points:

```python
set(range(1, 6))
```

Result:

```text
{1, 2, 3, 4, 5}
```

Merge them with the existing set:

```python
s |= {1, 2, 3, 4, 5}
```

The points `3`, `4`, and `5` are already present.

The set automatically ignores those duplicates.

Updated set:

```text
s = {1, 2, 3, 4, 5, 6}
```

Number of distinct points:

```text
len(s) = 6
```

### Iteration 3 — Third Car

Current interval:

```python
start = 4
end = 7
```

Generate the points:

```python
set(range(4, 8))
```

Result:

```text
{4, 5, 6, 7}
```

Merge them with the existing set:

```python
s |= {4, 5, 6, 7}
```

The points `4`, `5`, and `6` already exist.

Only the new point `7` increases the set size.

Final set:

```text
s = {1, 2, 3, 4, 5, 6, 7}
```

Number of distinct points:

```text
len(s) = 7
```

### Complete Dry Run Table

| Iteration | Start | End | Points Generated | Unique Points |
|---:|---:|---:|---|---:|
| Initial | — | — | Empty set | 0 |
| 1 | 3 | 6 | {3,4,5,6} | 4 |
| 2 | 1 | 5 | {1,2,3,4,5} | 6 |
| 3 | 4 | 7 | {4,5,6,7} | 7 |

### Visual Representation

```text
Car 1:       [3, 4, 5, 6]
Car 2:    [1, 2, 3, 4, 5]
Car 3:                [4, 5, 6, 7]

Covered:  [1, 2, 3, 4, 5, 6, 7]
```

### Final Output

```text
7
```

---

## 8. Why This Solution Works

Every integer point covered by a car is inserted into the set.

Since a set stores only unique values, overlapping intervals cannot cause the same point to be counted multiple times.

After processing all intervals:

- Every covered integer point is present in the set.
- Every point appears only once.
- Uncovered points are absent.

Therefore, the number of distinct covered points is exactly:

```python
len(s)
```

The solution correctly handles both overlapping and non-overlapping intervals.

---

## 9. Complexity Analysis

Let:

- `n` represent the number of cars.
- `L` represent the total number of integer points generated across all intervals:

\[
L = \sum_{i=1}^{n}(end_i-start_i+1)
\]

- `U` represent the number of distinct covered points.
- `R` represent the maximum length of an individual interval.

### Time Complexity — O(L) Expected

For each interval:

1. `range()` generates all the integer points.
2. `set()` creates a set from those points.
3. The `|=` operation merges the points into the main set.

Set insertion and lookup take O(1) expected time.

Therefore, the expected overall time complexity is:

\[
O\left(\sum_{i=1}^{n}(end_i-start_i+1)\right)
\]

Under the problem's fixed coordinate constraints, each interval contains at most 100 points, so this is O(n) for this bounded input domain.

### Space Complexity

The main set stores `U` distinct points.

Each iteration also creates a temporary set containing the points in the current interval.

Therefore, peak auxiliary space is:

\[
O(U+R)
\]

Under the given constraints, both `U` and `R` are at most 100. Thus, the auxiliary space is O(1) for this fixed coordinate domain.

---

## 10. Edge Cases

| Input | Expected Output | Explanation |
|---|---:|---|
| `[[1,1]]` | 1 | A single point |
| `[[1,5]]` | 5 | One complete interval |
| `[[1,3],[1,3]]` | 3 | Identical intervals |
| `[[1,3],[3,5]]` | 5 | One overlapping point |
| `[[1,3],[5,7]]` | 6 | No overlap |
| `[[1,5],[2,4],[3,6]]` | 6 | Nested and overlapping intervals |
| `[[100,100]]` | 1 | Maximum coordinate boundary |
| `[[1,100]]` | 100 | Entire coordinate range |

---

## 11. Approach Comparison

The same problem can be solved using different techniques.

| Approach | Main Idea | Time Complexity | Auxiliary Space |
|---|---|---|---|
| Set-Based Expansion | Generate every point and remove duplicates | O(L) expected | O(U + R) |
| Boolean Marking | Mark every covered coordinate in a fixed array | O(n + M) | O(M) |
| Difference Array | Record interval changes and calculate coverage using prefix sums | O(n + M) | O(M) |
| Sorting and Merging | Merge overlapping intervals and count their lengths | O(n log n) | Depends on implementation |

Here, `M` represents the size of the coordinate domain.

### Why I Used a Set

The set approach is straightforward and directly handles overlapping intervals.

Instead of explicitly checking whether each point has already been covered, I used the built-in uniqueness property of sets.

The problem has a small coordinate range, so generating the points individually is practical.

---

## 12. Further Learning — Difference Array Approach

Although my submitted implementation uses a set, this problem can also reinforce the difference array technique.

Instead of generating every point, a difference array records where coverage starts and ends.

For each interval:

```python
diff[start] += 1
diff[end + 1] -= 1
```

Then the running sum calculates how many intervals cover each point.

A positive running sum means the point is covered.

### Reference Implementation

```python
class Solution:
    def numberOfPoints(self, nums: List[List[int]]) -> int:
        diff = [0] * 102

        for start, end in nums:
            diff[start] += 1
            diff[end + 1] -= 1

        total = 0
        result = 0

        for i in range(1, 101):
            total += diff[i]

            if total > 0:
                result += 1

        return result
```

**Important:** This is a separate reference implementation for learning. It is not the code used in my submission.

### Difference Array Dry Run

Input:

```python
nums = [[3, 6], [1, 5], [4, 7]]
```

Record the changes:

| Interval | Positive Update | Negative Update |
|---|---|---|
| [3,6] | diff[3] += 1 | diff[7] -= 1 |
| [1,5] | diff[1] += 1 | diff[6] -= 1 |
| [4,7] | diff[4] += 1 | diff[8] -= 1 |

After calculating the running coverage:

| Point | Coverage |
|---:|---:|
| 1 | 1 |
| 2 | 1 |
| 3 | 2 |
| 4 | 3 |
| 5 | 3 |
| 6 | 2 |
| 7 | 1 |

All seven points have positive coverage.

Output:

```text
7
```

### What Is the Difference Between the Two Approaches?

**Set approach:**

- Explicitly generates all covered points.
- Uses set uniqueness to handle overlaps.
- Counts the size of the final set.

**Difference array approach:**

- Records only where coverage increases or decreases.
- Uses a running sum to reconstruct coverage.
- Counts positions where coverage is positive.

This distinction is important because both approaches solve the same problem, but they use different techniques.

---

## 13. Problem-Solving Attribution

| Contribution | Attribution |
|---|---|
| Understanding the Problem | Self-developed |
| Identifying Interval Expansion | Independent implementation |
| Using `range()` | Included in submitted implementation |
| Handling Inclusive Endpoints | Independent implementation |
| Using Python Sets | Independent implementation |
| Removing Duplicates | Handled through Set Union |
| Final Algorithm | User-written implementation |
| Difference Array Alternative | Reference learning only |

I submitted a set-based solution that generates every point in each interval and combines the results using set union.

I did not use the difference array implementation in my submitted code.

**Final Attribution:** Independent set-based implementation, based on the code shared.

**Difference Array Mastery:** Independent reattempt still required.

---

## 14. Concepts Practised

- Array traversal
- Nested interval processing
- Python sets
- Set union
- Duplicate elimination
- `range()` function
- Inclusive interval boundaries
- Integer point coverage
- Difference arrays (reference learning)
- Prefix sums (reference learning)

---

## 15. Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| 1854. Maximum Population Year | Easy | Difference Array |
| 1893. Check if All the Integers in a Range Are Covered | Easy | Difference Array |
| 2848. Points That Intersect With Cars | Easy | Set / Interval Coverage |
| 56. Merge Intervals | Medium | Interval Merging |
| 57. Insert Interval | Medium | Interval Processing |

---

## 16. My Problem-Solving Experience

I solved this problem using a Python set to store the points covered by all the cars.

The main idea was to generate the integer points for every interval and combine them using set union.

The important observation was that overlapping intervals should not increase the final count for points that were already present.

Using a set made duplicate handling straightforward without requiring me to manually check whether a point existed.

Although I had been introduced to the difference array technique in previous problems, I used a different approach for this submission.

This was useful because it allowed me to solve interval coverage using another data structure and compare the two techniques.

---

## 17. Key Learnings

1. Python sets automatically eliminate duplicate elements.
2. `range(start, end + 1)` includes both interval endpoints.
3. Set union combines multiple collections without retaining duplicates.
4. Interval overlap can be handled directly using a set.
5. The same interval coverage problem can be solved with sets, difference arrays, or interval merging.
6. A solution should be documented according to the algorithm actually submitted, not an alternative implementation.

## 18. Personal Takeaway

This problem helped me understand how a set can be used to handle overlapping intervals without manually checking every point for duplication.

I also learned that an array problem does not always require a prefix sum or running sum. Choosing the appropriate data structure can make the implementation much simpler.

I need to continue practising difference arrays independently because my submitted approach used set union rather than that technique.

## 19. Conclusion

I solved LeetCode 2848 — Points That Intersect With Cars using a set-based interval expansion approach.

The solution generates every integer point covered by each interval, combines the points using set union, and returns the number of unique points.

This problem strengthened my understanding of sets, range generation, duplicate elimination, and interval coverage while giving me an opportunity to compare the set approach with difference arrays.