"""
Given a array called piles where each indice stores a number of bananas and a integer h that stands the maximum hours we have to eat
Return the minimum eating rate that takes at most h hours long

Idea: How can we find how long is gonna take for us to finish all the bananas in the piles?
we add up all the element in the pile and divide they by the eating rate, ceiling this answer

How do we know whats number to pick from?
Sine we can only eat in pile per hours the minimum hour its gonna take is length of the piles which mean the max eating per hour is gonna be the biggest value in the pile to ensure that we finish all the bannas each hour
the minimum can just be 1

Then we binary search, until we find the mininmum eating rate
Ok issue: my current code ignores the constraint of eating only once per hour because we add up the total
Instead we can do the math on each indice
"""
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        
        l, r = 1, max(piles)
        res = 0

        while l <= r:
            m = (l+r) // 2
            hours = 0

            for val in piles:
                hours += math.ceil(val/m)
            
            if hours <= h:
                r = m - 1
                res = m
            else:
                l = m + 1

        return res



        



