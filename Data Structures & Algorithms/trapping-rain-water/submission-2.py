"""
We given an array heights where each indice stores the hheight of the bars, return the total amt of water that can be trapped between the bar in the array. Btw, the edges cannot hold water, the water can only be held between two bars that are taller than the height between them

To calculate the water trapped between two bars its min(l, r) * r - l -1. -1 since we're not including the bar. 
Observation, to even store water the bar has to be at least 2 point apart. 

Ok with the hint i was given the formula for trapped water at index i is given by : min(height[l], heigh[r] - height[i]), how can we use this
What if at each indice excluding corners we branch out to find a two bars that are greater than itself. This way we can find the water stored at each indice. 
Issue: this is very inefficient result in an o(n^2) solution

Ok after video: previous with my idea above the run time was very inefficient. What we can do instead is use two pointer left and right and also keep the maxheight of both left and right
From here base on which one is smaller we can more the indice then we can compute the the smaller indice with the maxl or maxr - height[i]
"""
class Solution:
    def trap(self, height: List[int]) -> int:
        
        res = 0

        l, r = 0, len(height) - 1
        maxleft, maxright = height[l], height[r]

        while l < r:

            if maxleft <= maxright:
                l += 1
                maxleft = max(maxleft, height[l])
                res += maxleft - height[l]
            else:
                r -= 1
                maxright = max(maxright, height[r])
                res += maxright - height[r]

        return res

