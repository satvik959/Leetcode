from collections import Counter

class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = Counter(arr)
        res = []

        for i in arr:
            if freq[i] == 1:
                res.append(i)

        if len(res) >= k:
            return res[k - 1]

        return ""