"""
given a list of strings, encode it by combining the string in anyway u want
but the decode should be able to return the original list of strings
Idea: we encode the string by length of string + # + the string, this way
when given to the decode it reads number# and know how to split up the 
string
how come i don't just put the number?, because the number can be more than
one character so that i have to keep reading until i reach #
"""
class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res += str(len(word)) + "#" + word
        
        return res

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            count = ''

            while s[i] != "#":
                count += s[i]
                i += 1
            
            res.append(s[i+1: i+int(count)+1])
            i += int(count) + 1
        
        return res