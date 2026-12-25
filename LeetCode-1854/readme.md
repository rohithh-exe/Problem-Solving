# LeetCode 1854 — Maximum Population Year

## Problem Information

| Information | Details |
|---|---|
| Problem Number | 1854 |
| Problem Name | Maximum Population Year |
| Difficulty | Easy |
| Language | Python |
| Topic | Array |
| Pattern | Difference Array / Prefix Sum |
| Status | Accepted |
| Date Solved | December 25, 2026 |

**Problem Link:** [Maximum Population Year](https://leetcode.com/problems/maximum-population-year/)

---

## Problem Statement

Given a 2D integer array `logs`, where each element contains the birth year and death year of a person, find the earliest year with the maximum population.

A person is counted in the population from their birth year until the year before their death.

If multiple years have the same maximum population, return the earliest year.

## Examples

### Example 1

```text
Input: logs = [[1993,1999],[2000,2010]]
Output: 1993
```

Both people belong to different time periods. The maximum population is `1`, which first occurs in 1993.

### Example 2

```text
Input: logs = [[1950,1961],[1960,1971],[1970,1981]]
Output: 1960
```

The population reaches `2` in both 1960 and 1970.

Since the earliest year is required, the output is `1960`.

## Constraints

- `1 <= logs.length <= 100`
- `1950 <= birth < death <= 2050`

---

## Approach — Difference Array With Prefix Sum

For this problem, I referred to a solution that uses the difference array technique combined with running sums.

Instead of calculating the population separately for every year, the approach records only the changes in population.

Whenever a person is born, the population increases by one.

Whenever a person dies, the population decreases by one.

By calculating the running sum of these changes, the actual population for each year can be obtained.

## Understanding Difference Arrays

A difference array stores changes between consecutive positions instead of storing the actual values directly.

For example, consider:

```python
logs = [[1950,1953],[1951,1954]]
```

The population changes are:

| Year | Population Change | Reason |
|---:|---:|---|
| 1950 | +1 | First person is born |
| 1951 | +1 | Second person is born |
| 1952 | 0 | No change |
| 1953 | -1 | First person dies |
| 1954 | -1 | Second person dies |

By calculating the running sum:

| Year | Population Change | Actual Population |
|---:|---:|---:|
| 1950 | +1 | 1 |
| 1951 | +1 | 2 |
| 1952 | 0 | 2 |
| 1953 | -1 | 1 |
| 1954 | -1 | 0 |

The maximum population is `2`, and the earliest year is `1951`.

---

## Final Python Solution

```python
class Solution:
    def maximumPopulation(self, logs: list[list[int]]) -> int:
        population = [0] * 101

        for birth, death in logs:
            population[birth - 1950] += 1
            population[death - 1950] -= 1

        total = 0
        maximum = 0
        year = 1950

        for i in range(101):
            total += population[i]

            if total > maximum:
                maximum = total
                year = i + 1950

        return year
```

## Variables Used

| Variable | Purpose |
|---|---|
| `logs` | Contains birth and death years |
| `population` | Stores population changes for each year |
| `birth` | Birth year of a person |
| `death` | Death year of a person |
| `total` | Maintains the current population |
| `maximum` | Stores the highest population found |
| `year` | Stores the earliest maximum population year |
| `i` | Current array index |

---

## Understanding Year Indexing

The years range from 1950 to 2050.

Instead of creating an array containing 2051 elements, the years are mapped to indices starting from zero.

```python
population = [0] * 101
```

The index is calculated using:

```python
index = year - 1950
```

| Year | Array Index |
|---:|---:|
| 1950 | 0 |
| 1951 | 1 |
| 1960 | 10 |
| 2000 | 50 |
| 2050 | 100 |

To convert the index back into a year:

```python
year = i + 1950
```

This allows all the required years to be represented using only 101 elements.

---

## Algorithm

1. Create a difference array containing 101 zeros.
2. Traverse every birth and death record.
3. Increase the value at the birth year index by one.
4. Decrease the value at the death year index by one.
5. Initialize `total` and `maximum` as zero.
6. Initialize `year` as 1950.
7. Traverse the difference array and calculate the running population.
8. Update the maximum population and year whenever a higher population is found.
9. Return the earliest year with the maximum population.

---

## Dry Run

### Input

```python
logs = [[1950,1961],[1960,1971],[1970,1981]]
```

### Step 1 — Record Population Changes

For the first person:

```python
population[0] += 1
population[11] -= 1
```

For the second person:

```python
population[10] += 1
population[21] -= 1
```

For the third person:

```python
population[20] += 1
population[31] -= 1
```

### Difference Array Representation

Only the years containing population changes are shown below. All remaining positions contain zero.

| Year | Index | Population Change |
|---:|---:|---:|
| 1950 | 0 | +1 |
| 1960 | 10 | +1 |
| 1961 | 11 | -1 |
| 1970 | 20 | +1 |
| 1971 | 21 | -1 |
| 1981 | 31 | -1 |

### Step 2 — Calculate the Running Population

Initial values:

```text
total   = 0
maximum = 0
year    = 1950
```

| Year | Change | Current Population | Maximum | Saved Year |
|---:|---:|---:|---:|---:|
| 1950 | +1 | 1 | 1 | 1950 |
| 1960 | +1 | 2 | 2 | 1960 |
| 1961 | -1 | 1 | 2 | 1960 |
| 1970 | +1 | 2 | 2 | 1960 |
| 1971 | -1 | 1 | 2 | 1960 |
| 1981 | -1 | 0 | 2 | 1960 |

The population remains unchanged between the listed years.

### Population Timeline

```text
1950–1959 : 1
1960      : 2
1961–1969 : 1
1970      : 2
1971–1980 : 1
1981–2050 : 0
```

The maximum population is `2`, which first occurs in 1960.

### Final Output

```text
1960
```

---

## Why Is the Death Year Excluded?

A person is not included in the population during their death year.

For example:

```python
logs = [[1950,1953]]
```

The person is counted during:

```text
1950, 1951, 1952
```

The person is not counted in 1953.

Therefore, the population is decreased directly at the death year index.

```python
population[death - 1950] -= 1
```

## Why Use `>` Instead of `>=`?

```python
if total > maximum:
    maximum = total
    year = i + 1950
```

The problem requires the earliest year when multiple years have the same maximum population.

Using `>` updates the result only when a strictly higher population is found.

Using `>=` would overwrite the earlier year whenever the same maximum population appeared again.

---

## Why This Solution Works

The difference array records every increase and decrease in population.

When the running sum is calculated, all previous births increase the current population, while all previous deaths decrease it.

Therefore, the running sum represents the exact number of people alive during the current year.

Since the years are traversed in ascending order and the result is updated only when a strictly higher population is found, the earliest maximum population year is preserved.

---

## Complexity Analysis

### Time Complexity — O(n)

Let `n` represent the number of birth and death records.

- Recording all population changes takes O(n).
- Traversing the difference array takes O(101).

```text
O(n) + O(101) = O(n)
```

**Overall Time Complexity: O(n)**

### Space Complexity — O(1)

The difference array always contains 101 elements, regardless of the number of records.

Since the year range is fixed, the auxiliary space remains constant.

**Overall Auxiliary Space Complexity: O(1)**

If the year range were variable, the space complexity would be O(Y), where `Y` represents the number of years.

---

## Approach Comparison

| Approach | Time Complexity | Auxiliary Space |
|---|---|---|
| Checking Every Person for Every Year | O(n × Y) | O(1) |
| Direct Population Counting | O(n × Y) | O(Y) |
| Difference Array With Prefix Sum | O(n + Y) | O(Y) |

Here, `Y` represents the number of years in the given range.

Since this problem has a fixed year range of 101 positions, the difference array solution has O(n) time and O(1) auxiliary space complexity.

The first two approaches are included for theoretical comparison and were not implemented or submitted.

---

## Edge Cases

| Input | Expected Output | Reason |
|---|---:|---|
| `[[1950,1951]]` | 1950 | Single person |
| `[[1950,2050]]` | 1950 | Maximum possible lifespan within the range |
| `[[1950,1960],[1960,1970]]` | 1950 | Non-overlapping lifespans |
| `[[1950,2000],[1950,2000]]` | 1950 | Identical lifespans |
| `[[2049,2050]]` | 2049 | Upper year boundary |
| `[[1950,1955],[1952,1957]]` | 1952 | Overlapping lifespans |
| `[[1993,1999],[2000,2010]]` | 1993 | Multiple years with equal maximum population |

---

## Submission Results

| Metric | Result |
|---|---|
| Submission Status | Accepted |
| Test Cases Passed | 53/53 |
| Runtime | 0 ms |
| Runtime Beats | 100.00% |
| Memory Usage | 19.25 MB |
| Memory Beats | 30.31% |
| Time Complexity | O(n) |
| Auxiliary Space Complexity | O(1) |
| Submitted On | December 25, 2026 |

---

## Important Implementation Considerations

| Consideration | Explanation |
|---|---|
| Year indexing | Subtract 1950 to obtain the array index |
| Array size | Use 101 elements to include both boundary years |
| Birth year | Increase the population by one |
| Death year | Decrease the population by one |
| Actual population | Calculate using the running sum |
| Equal maximum population | Preserve the earliest year using `>` |

## Concepts Practised

- Array traversal
- Difference array
- Running sum
- Prefix sum
- Index mapping
- Maximum value tracking
- Range-based calculations
- Fixed-size array optimization
- Handling equal maximum values

## Related Problems

| Problem | Difficulty | Concept |
|---|---|---|
| 1480. Running Sum of 1D Array | Easy | Running Sum |
| 1732. Find the Highest Altitude | Easy | Maximum Tracking |
| 724. Find Pivot Index | Easy | Running Sum |
| 2574. Left and Right Sum Differences | Easy | Prefix and Suffix Sum |
| 1413. Minimum Value to Get Positive Step by Step Sum | Easy | Minimum Tracking |
| 303. Range Sum Query - Immutable | Easy | Prefix Sum Precomputation |

---

## Problem-Solving Attribution

| Contribution | Attribution |
|---|---|
| Independent Initial Attempt | Not attempted |
| Pattern Recognition | Solution-assisted |
| Difference Array Approach | Provided solution |
| Year Index Mapping | Provided solution |
| Running Sum Logic | Provided solution |
| Maximum Population Tracking | Provided solution |
| Final Accepted Implementation | Solution-assisted |
| Independent Reattempt | Pending |

For this problem, I directly referred to the provided solution instead of developing the approach independently.

Although the solution was accepted with optimal complexity, I cannot consider this problem independently solved.

**Final Attribution:** Solution-assisted.

**Independent Reattempt:** Required.

---

## My Problem-Solving Experience

This problem introduced a different application of prefix sums using the difference array technique.

Instead of updating the population for every year individually, the solution records changes at the beginning and end of each person's lifespan.

The running sum is then used to reconstruct the actual population.

I need to independently implement this technique before considering it a pattern that I have mastered.

## Key Learnings

- Difference arrays can represent changes across ranges efficiently.
- Prefix sums can reconstruct actual values from recorded changes.
- Large index values can be mapped to smaller array indices.
- A strict comparison helps preserve the earliest valid result.
- Fixed-size arrays can have constant auxiliary space complexity.
- An accepted submission does not necessarily demonstrate independent problem-solving ability.

## Personal Takeaway

I completed this problem using a provided solution rather than attempting it independently.

Since the difference array technique is new to me, I need to spend more time understanding how range updates and prefix sums work together.

I should reattempt this problem without referring to the solution and practise similar problems to strengthen my understanding.

## Conclusion

I completed the Maximum Population Year problem using the difference array and prefix sum approach with O(n) time complexity and O(1) auxiliary space for the fixed year range.

This problem introduced me to an efficient technique for handling range-based changes without updating every individual position.