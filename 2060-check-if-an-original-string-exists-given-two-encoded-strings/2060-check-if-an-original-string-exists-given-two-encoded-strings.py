from functools import cache

class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        n = len(s1)
        m = len(s2)

        @cache
        def dfs(i, j, diff):

            if i == n and j == m:
                return diff == 0

            # Process digits in s1
            if diff <= 0 and i < n and s1[i].isdigit():
                num = 0

                for p in range(i, n):
                    if not s1[p].isdigit():
                        break

                    num = num * 10 + int(s1[p])

                    if dfs(p + 1, j, diff + num):
                        return True

            # Process digits in s2
            if diff >= 0 and j < m and s2[j].isdigit():
                num = 0

                for p in range(j, m):
                    if not s2[p].isdigit():
                        break

                    num = num * 10 + int(s2[p])

                    if dfs(i, p + 1, diff - num):
                        return True

            # s1 has extra unmatched characters
            if diff > 0:
                if j < m and s2[j].isalpha():
                    return dfs(i, j + 1, diff - 1)

            # s2 has extra unmatched characters
            elif diff < 0:
                if i < n and s1[i].isalpha():
                    return dfs(i + 1, j, diff + 1)

            # Both strings are aligned
            else:
                if i < n and j < m:
                    if s1[i].isalpha() and s1[i] == s2[j]:
                        return dfs(i + 1, j + 1, 0)

            return False

        return dfs(0, 0, 0)