class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = {}
        result = []
        bucket = []

        for i in nums:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        for i in range(len(nums) + 1):
            bucket.append([])

        for key, value in freq.items():
            bucket[value].append(key)

        for i in range(len(bucket) - 1, 0, -1):
            for num in bucket[i]:
                result.append(num)
                if len(result) == k:
                    return result




