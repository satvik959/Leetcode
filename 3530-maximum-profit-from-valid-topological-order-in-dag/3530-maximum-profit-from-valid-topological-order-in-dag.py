class Solution:
    def maxProfit(self, n: int, edges: list[list[int]], score: list[int]) -> int:
        pre = [0] * n

        for u, v in edges:
            pre[v] |= 1 << u

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1:
                continue

            pos = mask.bit_count() + 1

            remaining = ((1 << n) - 1) ^ mask

            while remaining:
                bit = remaining & -remaining
                i = bit.bit_length() - 1
                remaining ^= bit

                if (mask & pre[i]) == pre[i]:
                    new = mask | bit

                    dp[new] = max(dp[new], dp[mask] + score[i] * pos)

        return dp[(1 << n) - 1]