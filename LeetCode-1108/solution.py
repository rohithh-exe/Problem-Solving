class Solution:
    def defangIPaddr(self, address: str) -> str:
        l = list(address)
        q = []
        for i in range(len(l)):
            if l[i] == '.':
                q.append("[.]")
            else:
                q.append(l[i])
        return "".join(q)