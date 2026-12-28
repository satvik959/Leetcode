class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])

                diff[l] += 1
                diff[r + 1] -= 1

        for i in range(1, n):
            diff[i] += diff[i - 1]

        count = 0
        i = 0

        while i < n:
            if diff[i] == 0:
                count += 1
                i += 3
            else:
                i += 1

        return count