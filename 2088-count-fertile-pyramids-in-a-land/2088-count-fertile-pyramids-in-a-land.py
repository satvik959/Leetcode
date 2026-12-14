class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        ans = 0

        def count(grid):
            dp = [[0] * n for _ in range(m)]
            total = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):

                    if grid[i][j] == 0:
                        continue

                    dp[i][j] = 1

                    if i + 1 < m and 0 < j < n - 1:
                        dp[i][j] = 1 + min(
                            dp[i + 1][j - 1],
                            dp[i + 1][j],
                            dp[i + 1][j + 1]
                        )

                    total += dp[i][j] - 1

            return total

        ans += count(grid)
        ans += count(grid[::-1])

        return ans