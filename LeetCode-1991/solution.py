class Solution:
    def findMiddleIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0

        for i in range(len(nums)):
            total -= nums[i]
            if total == left:
                return i
            left += nums[i]

        return -1