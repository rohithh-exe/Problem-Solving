class Solution:
    def applyOperations(self, nums: list[int]) -> list[int]:
        count = 0

        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                nums[i] = nums[i] * 2
                nums[i + 1] = 0

        for i in range(len(nums)):
            if nums[i] > 0:
                nums[i], nums[count] = nums[count], nums[i]
                count += 1

        return nums