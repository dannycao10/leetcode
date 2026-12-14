class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        globalMax = nums[0]
        globalMin = nums[0]
        curMax = 0
        curMin = 0
        total = 0

        for n in nums:
            curMin = min(curMin + n, n)
            curMax = max(curMax + n, n)
            total += n
            globalMin = min(globalMin, curMin)
            globalMax = max(globalMax, curMax) 

        return max(globalMax, total - globalMin) if globalMax >= 0 else globalMax