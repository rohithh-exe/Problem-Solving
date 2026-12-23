class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        minimum = 0
        total = 0
        for i in range(len(nums)):
            total += nums[i]
            minimum = min(minimum,total)
        return 1 - minimum