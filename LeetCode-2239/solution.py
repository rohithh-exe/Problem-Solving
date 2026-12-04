class Solution:
    def findClosestNumber(self, nums: list[int]) -> int:
        copy = []

        for i in range(len(nums)):
            copy.append(abs(nums[i]))

        distance = copy[0]
        trace = 0

        for i in range(1, len(copy)):
            if copy[i] < distance:
                distance = copy[i]
                trace = i
            elif copy[i] == distance:
                if nums[i] > nums[trace]:
                    trace = i

        return nums[trace]




