from bisect import bisect_right

class Solution:
    def answerQueries(self, nums: list[int], queries: list[int]) -> list[int]:
        nums.sort()

        prefix = []
        total = 0

        for num in nums:
            total += num
            prefix.append(total)

        res = []

        for query in queries:
            res.append(bisect_right(prefix, query))

        return res