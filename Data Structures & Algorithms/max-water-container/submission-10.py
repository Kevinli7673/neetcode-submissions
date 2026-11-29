"""
Given a array heights, where each indice represent that height of the bar, return the container that contains the most water - height * lowest height of two bars

Brute force: we find every single combination of two bars however this would be o(n)^2.

Lets have two pointers left and right both on opposite of the array
We will move the smaller height bar in by one. Why is that?
Because the limiting factor that is hindering our container is the height of the smalller bar because we calculate hieght by (min(left, right) * distance). Distance isn't the hindering part, its actually something that we reduce to have the opportunity to find a higher bar that would replace the height we shrunk
"""
class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        res = 0
        l, r = 0, len(heights) - 1

        while l < r:

            res = max(res, min(heights[l], heights[r]) * (r-l))
            if heights[l] <= heights[r]:
                l += 1
            else:
                r -= 1
        
        return res