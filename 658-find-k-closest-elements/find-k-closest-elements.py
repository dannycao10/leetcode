class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        res = deque()

        for n in arr:
            if len(res) < k:
                res.append(n)
            elif abs(n - x) < abs(res[0] - x):
                res.popleft()
                res.append(n)
        return list(res)