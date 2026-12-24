class Solution:
    def sumOddLengthSubarrays(self, arr: list[int]) -> int:
        total = 0
        n = len(arr)

        for i in range(n):
            left = i + 1
            right = n - i
            count = left * right
            odd = (count + 1) // 2
            total += arr[i] * odd

        return total
