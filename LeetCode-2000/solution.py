class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        c = 0

        if ch not in word:
            return word
        else:
            word = list(word)

            for i in word:
                if i == ch:
                    break
                else:
                    c += 1

            for i in range((c + 1) // 2):
                word[i], word[c] = word[c], word[i]
                c -= 1

            return "".join(word)