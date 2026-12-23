class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        res = -1
        for i in range(len(nums)):
            total -= nums[i]
            if total == left:
                return i
            left += nums[i]
        return res
