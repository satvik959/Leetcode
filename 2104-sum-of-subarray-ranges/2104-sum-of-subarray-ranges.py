class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans = 0

        for i in range(len(nums)):
            small = nums[i]
            large = nums[i]

            for j in range(i, len(nums)):
                small = min(small, nums[j])
                large = max(large, nums[j])

                ans += large - small

        return ans