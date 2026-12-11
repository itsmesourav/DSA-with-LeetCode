class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i] = minimum index in t where s[:i] finishes matching (-1 for empty prefix)
        pref = [m] * (n + 1)
        pref[0] = -1
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i + 1] = j
            j += 1

        # Already a subsequence without any replacement
        if pref[n] < m:
            return True

        # suff[i] = maximum index in t where s[i+1:] starts matching (m for empty suffix)
        suff = [-1] * n
        suff[n - 1] = m
        j = m - 1
        for i in range(n - 1, 0, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i - 1] = j
            j -= 1

        # Check if replacing s[i] leaves at least one valid character between pref[i] and suff[i]
        for i in range(n):
            if pref[i] + 1 < suff[i]:
                return True

        return False