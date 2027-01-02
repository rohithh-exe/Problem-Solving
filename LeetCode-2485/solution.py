class Solution:
    def pivotInteger(self, n: int) -> int:
        total = 0
        left = 0
        pivot = -1
        for i in range(1, n + 1):
            total += i
        for i in range(1, n + 1):
            left += i
            if left == total:
                pivot = i
            total -= i
        return pivot
