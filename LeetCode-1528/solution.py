class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        q = list(s)
        for i in range(len(indices)):
            q[indices[i]] = s[i]
        return "".join(q)