class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        maximum = nums[0]
        result = 0
        repeat = 0
        for i in range(1,len(nums)):
            if nums[i] > maximum:
                maximum = nums[i]
                repeat = 0
            elif nums[i] == maximum:
                repeat += 1
        if repeat > 0:
            return -1
        for i in range(len(nums)):
            if nums[i] == maximum:
                continue
            elif nums[i] * 2 > maximum:
                result = -1
                break
            else:
                result = 1
        if result == -1:
            return -1
        elif len(nums) == 1:
            return 0
        else:
            return nums.index(maximum) 
        