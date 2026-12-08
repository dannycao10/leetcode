class Solution:
    def maxTurbulenceSize(self, arr: list[int]) -> int:
        res = 1
        cur = 1

        for i in range(1, len(arr)):
            if arr[i] == arr[i - 1]:
                cur = 0
            elif i > 1 and arr[i] <= arr[i - 1] <= arr[i - 2] or arr[i] >= arr[i - 1] >= arr[i - 2]:
                cur = 1
            
            cur += 1
            res = max(cur, res)
        
        return res
            