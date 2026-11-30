class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        q = 0
        for i in range(len(sentences)):
            b = sentences[i].count(" ") + 1
            if b > q:
                q = b
        return q