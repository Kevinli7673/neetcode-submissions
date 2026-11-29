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
            
            if not stack or (stack[-1] > 0 and ast > 0) or (stack[-1] < 0 and ast < 0):
                stack.append(ast)
                continue

            if stack and stack[-1] > 0 and ast < 0:
                while stack and stack[-1] > 0 and ast < 0:
                    diff = stack[-1] - abs(ast)
                    if diff > 0:
                        break
                    elif diff < 0:
                        stack.pop()
                        if not stack or stack[-1] < 0:
                            stack.append(ast)
                            break
                    else:
                        stack.pop()
                        break
            else:
                stack.append(ast)

        return stack
                        
