class Solution:
    def pivotArray(self, nums: list[int], pivot: int) -> list[int]:
        l = []
        g = []
        p = []

        for i in range(len(nums)):
            if nums[i] < pivot:
                l.append(nums[i])
            elif nums[i] > pivot:
                g.append(nums[i])
            else:
                p.append(nums[i])

        return l + p + g