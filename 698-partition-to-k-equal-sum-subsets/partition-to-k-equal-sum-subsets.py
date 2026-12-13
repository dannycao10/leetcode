class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        sumN = sum(nums)
        if sumN % k:
            return False
        
        target = sumN // k
        nums.sort(reverse = True)
        visited = [False] * len(nums)
        
        def backtrack(i, total, k):
            if k == 0:
                return True
            if target == total:
                return backtrack(0, 0, k - 1)
            
            for j in range(i, len(nums)):
                if visited[j] or total + nums[j] > target:
                    continue
                visited[j] = True
                if backtrack(j + 1, total + nums[j], k):
                    return True
                visited[j] = False
                if not total: # pruning
                    return False
            return False
        
        return backtrack(0, 0, k)