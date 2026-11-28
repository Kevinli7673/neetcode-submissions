"""
Given a array nums, return a array where each indice is the product of 
everything itself
Idea: find the prefix and suffix product of the array and use that to 
find the product of everything but the indice
"""
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        res = []

        postfix = [1] * len(nums)
        prefix = [1] * len(nums)

        for i in range(1, len(nums)):
            prefix[i] = nums[i-1] * prefix[i-1]
        
        for i in range(len(nums)-2, -1, -1):
            postfix[i] = nums[i+1] * postfix[i+1]
        
        for i in range(len(postfix)):
            res.append(prefix[i] * postfix[i])
        
        return res