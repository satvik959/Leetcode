class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        nums = sorted(nums, key=abs, reverse=True)

        return abs(nums[0] * nums[1]) * 100000