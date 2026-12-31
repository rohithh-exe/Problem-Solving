class Solution:
    def countPairs(self, nums: List[int], k: int) -> int:
        cnt, indices = 0, defaultdict(list)
        for i, num in enumerate(nums):
            for j in indices[num]:
                if i * j % k == 0:
                    cnt += 1
            indices[num].append(i)
        return cnt