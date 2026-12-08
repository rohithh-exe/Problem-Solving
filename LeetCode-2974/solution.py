class Solution:
    def numberGame(self, nums: List[int]) -> List[int]:
        arr = sorted(nums)
        for i in range(1,len(nums),2):
            arr[i - 1] , arr[i] = arr[i] , arr[i - 1]
        return arr         