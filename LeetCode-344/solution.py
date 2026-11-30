class Solution:
    def reverseString(self, s: list[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        p = len(s) - 1
        for i in range(len(s)//2):
            s[i] , s[p] = s[p] , s[i]
            p -= 1