"""
Given a array called piles where each indice holds the amt of bannas in that piles, we want to pick the slowest eating rate under or equal to h (another integer given to us). Also with the eating rate, we can only eat from another piles if we have finished our current pile. Essentially what this means is that we cannot eat more than once per hour 

Idea: The fastest we can eat is length of array, for example we have 3 piles its gonna take us 3 hrs to eat that much piles because of the limitation f 1 pile per hour. And to get that time we have to eat ate a rate of the biggest pile so that we can finish that piles in an hour. The slowest we can eat is also 1 hr. 
This allows us to binary search between the two boundaries to find the slowest eating rate. 
"""
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        res = max(piles)

        l, r = 1, max(piles)

        while l <= r:
            temp = 0
            m = (l+r) // 2

            for p in piles:
                temp += math.ceil(p/m)

            if temp <= h:
                r = m -1
                res = m
            else:
                l = m + 1
        
        return res