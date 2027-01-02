class Solution:
    def returnToBoundaryCount(self, nums: list[int]) -> int:
        count = 0
        tot = 0
        for i in range(len(nums)):
            tot += nums[i]
            if tot == 0:
                count += 1
        return count
