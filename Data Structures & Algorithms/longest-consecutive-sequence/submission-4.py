"""
Given an array nums, return the length of the longest continuing sequence which mean the number keeps increasing by 1
Brute force is we start at one indice, iterate through the array
to find if element + 1 exist, if so we restart the loop again
Is there a way for us to remove this loop: with a set, we can keep track of all the numbers that we have seen
At each indice we can check if element + 1 is in set else we keep continuing, also check if element - 1 doesn't exist because this tells us that we are at the beginning of a sequence

ok issue with the iteration above, we check element - 1 to make sure
that we're starting at the front of the sequence, however, theres
a chance that we haven't even added that to the set yet so when we 
reach that element we don't actually count that sequence length

what we can do instead is make the array into a set first, then
we can do that
"""
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        res = 0
        seen = set(nums)

        for n in seen:
            i = 0
            count = 0

            if n - 1 not in seen:
                while n + i in seen:
                    count += 1
                    i += 1
            
            res = max(count, res)

        return res
