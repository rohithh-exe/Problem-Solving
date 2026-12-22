class Solution:
    def leftRightDifference(self, nums: list[int]) -> list[int]:
        total = sum(nums)
        left = 0
        res = []

        for i in range(len(nums)):
            total -= nums[i]
            res.append(abs(left - total))
            left += nums[i]

        return res
