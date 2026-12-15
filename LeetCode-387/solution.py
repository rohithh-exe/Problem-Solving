class Solution:
    def firstUniqChar(self, s: str) -> int:
        freq = {}
        result = -1
        for i in s:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        for j in freq:
            if freq[j] == 1:
                result = s.index(j)
                break
        return result
        