class Solution:
    def sortColors(self, nums: list[int]) -> None:
        z = 0
        t = -1
        i = 0

        while i <= len(nums) + t:
            if nums[i] == 0:
                nums[z], nums[i] = nums[i], nums[z]
                z += 1
                i += 1
            elif nums[i] == 2:
                nums[t], nums[i] = nums[i], nums[t]
                t -= 1
            else:
                i += 1
