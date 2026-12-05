class Solution:
    def maxProductDifference(self, nums: list[int]) -> int:
        nums.sort()
        maximum = nums[-1] * nums[-2]
        minimum = nums[0] * nums[1]
        return maximum - minimum
