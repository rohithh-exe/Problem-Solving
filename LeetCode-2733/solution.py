class Solution:
    def findNonMinOrMax(self, nums: List[int]) -> int:
        minimum = nums[0]
        maximum = nums[0]
        result = -1
        for i in range(len(nums)):
            if nums[i] < minimum:
                minimum = nums[i]
            if nums[i] > maximum:
                maximum = nums[i]
        for i in range(len(nums)):
            if nums[i] != minimum and nums[i] != maximum:
                result = nums[i]
        return result
        
