"""
Given a string that contains pranetheses, determine if that string
is a valid parentheses, which mean that each open bracket is closed
by the same closing bracket. Open bracket close in correct order and
every close bracket have a corresponding open bracket of the same type.

This is very similar to palidrome where we can use two pointer, because
we want to link the opening and closing bracket together (if the length of the string isn't even we already know that i isn't valid)
Another method we can do is using a stack: for each char in the string
if the stack is empty or curr char is opening parentheses we continue, however if its a closing bracket we check if the top of the stack is opening same type else we know that this isn't a valid parenthese
also if the stack isn't empty by the time we finish iterating through the entire string we know that it isn't valid
"""

class Solution:
    def isValid(self, s: str) -> bool:
        
        stack = []
        opening = "([{"
        closing = ")]}"

        for char in s:

            if not stack or char in opening:
                stack.append(char)

            elif char in closing:
                
                if char == ')':
                    if stack[-1] == '(':
                        stack.pop()
                        continue
                    else:
                        stack.append(char)
                elif char == ']':
                    if stack[-1] == '[':
                        stack.pop()
                        continue
                    else:
                        stack.append(char)
                elif char == '}':
                    if stack[-1] == '{':
                        stack.pop()
                        continue
                    else:
                        stack.append(char)
        
        return len(stack) == 0