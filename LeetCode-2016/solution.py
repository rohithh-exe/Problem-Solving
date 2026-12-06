class Solution:
    def maximumDifference(self, nums: List[int]) -> int:
        mini = nums[0]
        diff = 0
        for i in range(1,len(nums)):
            if nums[i] < mini:
                mini = nums[i]
            else:
                diff1 = nums[i] - mini
                diff = max(diff1,diff)
        if diff == 0:
            return -1
        return diff