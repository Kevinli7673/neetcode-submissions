"""
Given a array that was rotated between 1 - n times (n is len of array), return the minimum in the array, in logn time

Brainstorming: Given this that we want to find a logn algorithm, this leads us to binary search. The array is imaginarly broken up into 2 parts, we'll use 3 pointers to define the parts (l, m, r). If l < m, we know that that section is in order and we'll search right side. Why? because we know that every number from the l and m pointer is increasing and we know the breaking point which is the number that doesn't keep increasing is the smallest number. However if l is > m then we search that part of the array.
Also if l < r then we know that the left pointer is the smallest value. Why? because when we rotate the array, the biggest value is always going to the left side and if the left is smaller than the right side we know that left is the smallest

Idea: We use l, m, and r pointer to find the portion of the array that isn't in ascending order, and we keep breaking the array into portions until l value is <= r or until they reach the same indice
"""
class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        res = nums[0]
        l, r = 0, len(nums)-1

        while l <= r:
            if nums[l] <= nums[r]:
                return min(res, nums[l])
            
            m = (l + r) // 2

            if nums[l] <= nums[m]:
                l = m + 1
            else:
                res = min(res, nums[m])
                print(res)
                r = m - 1
        
        return res