class Solution:
    def getMinDistance(self, nums: list[int], target: int, start: int) -> int:
        minimum = abs(nums.index(target) - start)
        for i in range(len(nums)):
            if nums[i] == target:
                if abs(i - start) < minimum :
                    minimum = abs(i - start)
        return minimum 