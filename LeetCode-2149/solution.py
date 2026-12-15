class Solution:
    def rearrangeArray(self, nums: list[int]) -> list[int]:
        p = []
        n = []
        output = []
        for i in range(len(nums)):
            if nums[i] > 0:
                p.append(nums[i])
            elif nums[i] < 0:
                n.append(nums[i])
        for i in range(len(p)):
            output.append(p[i])
            output.append(n[i])
        return output
