class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        k = 0
        p = 0
        prev = None

        for i in range(len(nums)):
            if nums[i] == prev:
                p += 1
            else:
                p = 1

            prev = nums[i]

            if p <= 2:
                nums[k] = nums[i]
                k += 1

        return k
        