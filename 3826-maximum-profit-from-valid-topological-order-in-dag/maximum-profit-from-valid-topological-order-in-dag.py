
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        pre = [0] * n

        # Store prerequisites of each node
        for u, v in edges:
            pre[v] |= (1 << u)

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            # Find nodes that are not processed yet
            remaining = ((1 << n) - 1) ^ mask

            while remaining:
                bit = remaining & -remaining
                node = bit.bit_length() - 1

                # Check whether all prerequisites are processed
                if (pre[node] & mask) == pre[node]:
                    new_mask = mask | bit

                    profit = dp[mask] + score[node] * pos

                    dp[new_mask] = max(dp[new_mask], profit)

                remaining -= bit

        return dp[(1 << n) - 1]
