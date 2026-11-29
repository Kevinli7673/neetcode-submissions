"""
Given an array of asteriods, where the indice indictates the position
and the abs val of the element is the size
positives means the asteriod is going right while neg is left
a positive will collid with neg, smaller one being destroyed, if same both are destroyed
return the array of asteriod after the collisions have occurred
"""
class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
         
        stack = []

        for ast in asteroids:
            
            while(stack and stack[-1] > 0 and ast < 0):
                diff = stack[-1] + ast

                if diff == 0:
                    stack.pop()
                    ast = 0
                elif diff > 0:
                    ast = 0
                else:
                    stack.pop()
            
            if ast:
                stack.append(ast)

        return stack
                        
