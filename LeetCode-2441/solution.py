class Solution:
    def findMaxK(self, nums: list[int]) -> int:
        number = -1
        new = set(nums)
        for i in range(len(nums)):
            if -nums[i] in new and nums[i] >= abs(number):
                number = abs(nums[i])
        return number