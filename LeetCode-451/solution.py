class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        bucket = []
        result = []
        for i in s:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1
        for i in range(len(s) + 1):
            bucket.append([])
        for key,value in freq.items():
            bucket[value].append(key)
        for i in range(len(bucket)-1,0,-1):
            for j in bucket[i]:
                result.append(j * i)
        return "".join(result)

