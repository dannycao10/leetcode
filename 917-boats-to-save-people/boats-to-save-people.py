class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        l, r = 0, len(people) - 1
        people.sort(reverse = True)
        res = 0

        while l <= r:
            if people[l] + people[r] <= limit:
                r -= 1
            l += 1
    
            res += 1
        
        return res