class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        if len(freq) <= k:
            return 0

        frequencies = sorted(freq.values())

        deletions = 0
        extra = len(freq) - k

        for i in range(extra):
            deletions += frequencies[i]

        return deletions