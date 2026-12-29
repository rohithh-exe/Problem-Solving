class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total = sum(nums)
        left = 0
        rd = len(nums)
        minimum = 0
        minimum_diff = float('inf')

        for i in range(len(nums)):
            total -= nums[i]
            left += nums[i]
            rd -= 1

            if rd == 0:
                rd = 1

            current = abs((left // (i + 1)) - (total // rd))

            if current < minimum_diff:
                minimum_diff = current
                minimum = i

        return minimum
    
    