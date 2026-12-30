class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        freq = {}

        # Step 1: Count frequency of each string
        for s in arr:
            freq[s] = freq.get(s, 0) + 1

        # Step 2: Find the kth string appearing only once
        for s in arr:
            if freq[s] == 1:
                k -= 1

                if k == 0:
                    return s

        return ""
