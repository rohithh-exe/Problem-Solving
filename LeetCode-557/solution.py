class Solution:
    def reverseWords(self, s: str) -> str:
        p = s.split(" ")

        for i in range(len(p)):
            chars = list(p[i])
            q = len(chars) - 1

            for j in range(len(chars) // 2):
                chars[j], chars[q] = chars[q], chars[j]
                q -= 1

            p[i] = "".join(chars)

        return " ".join(p)
