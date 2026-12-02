"""
Given a unsigned integer, return the amt of 1 bits in its binary representation

Idea: we have a loop running until n>>i is <= 0: because right operator
halfs the integer, letting us iterate through each bit that is necessary
Then we check whether 1&(n>>i) to figure out if there a 1 digit or not
"""
class Solution:
    def hammingWeight(self, n: int) -> int:
        res = i = 0

        while(n>>i != 0):

            if(1&(n>>i)):
                res += 1
            i += 1
        
        return res