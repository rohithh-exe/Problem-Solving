class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        nums = sorted(list(dict.fromkeys(nums)),reverse = True)
        if len(nums) >= 3:
            return nums[2]
        else:
            return max(nums)