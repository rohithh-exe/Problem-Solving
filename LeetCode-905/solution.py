class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        z = 0

        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[i], nums[z] = nums[z], nums[i]
                z += 1

        return nums