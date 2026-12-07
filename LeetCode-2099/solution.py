class Solution:
    def maxSubsequence(self, nums: list[int], k: int) -> list[int]:
        result = sorted(nums, reverse=True)
        final = []
        freq = {}

        # Select the k largest elements
        for i in range(k, len(result)):
            result.pop()

        # Count the selected elements
        for i in result:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        # Preserve the original order
        for i in nums:
            if i in freq and freq[i] > 0:
                final.append(i)
                freq[i] -= 1

        return final