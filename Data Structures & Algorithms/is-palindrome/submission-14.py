"""
Given a string, check if its a valid palindrome - read the same front
and back. Ignore all non-alphanumeric characters
We can do this in one iteration, two pointers left and right, each one
on the end of each side of the string
we iterate until they cross, checking whether the left and right pointers are the same or not
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        l, r = 0, len(s) - 1

        while l < r:
            
            while( l < r and not s[l].isalnum()):
                l += 1
            while(l < r and not s[r].isalnum()):
                r -= 1
            
            if s[l].lower() != s[r].lower():
                return False
            
            l += 1
            r -= 1
        
        return True