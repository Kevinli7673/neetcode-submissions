"""
So give an array where every integer appears twice except one, and return that integer that only appears once O(n) runtime + O(1) extra space

Brute force: we can use a hashmap that contains the count each element however this is O(n) space
Idea: we can use bitwise operator XOR - this is because with duplicates they will cancel each other out
so have a varable storing the sum of all the elemtn in the array and well find the one without a pair because the pairs will just cancel themself out
"""
class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        
        res = 0

        for val in nums:
            res = res ^ val

        return res

