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

            if not stack:
                stack.append(ast)
                continue
            
            if ((stack[-1] > 0 and ast > 0) or (stack[-1] < 0 and ast < 0)):
                stack.append(ast)
                continue

            if stack[-1] > 0:
                if ast < 0:
                    while stack and stack[-1] > 0:
                        if abs(ast) == stack[-1]:
                            stack.pop()
                            break
                        elif abs(ast) > stack[-1]:
                            stack.pop()
                            if not stack or stack[-1] < 0:
                                stack.append(ast)
                        else:
                            break
            else:
                stack.append(ast)

        return stack
                        
