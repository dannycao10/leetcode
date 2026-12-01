class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        rq = deque()
        dq = deque()
        for i, s in enumerate(list(senate)):
            if s == "R":
                rq.append(i)
            else:
                dq.append(i)
        
        while rq and dq:
            r, d = rq.popleft(), dq.popleft()
            if r < d:
                rq.append(r + len(senate))
            else:
                dq.append(d + len(senate))
        
        return "Radiant" if rq else "Dire"