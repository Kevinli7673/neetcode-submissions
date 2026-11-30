"""
Given a array temperatures where each indice represents the day and the
element represents the temperature of that day, return a array which 
each indice stores the amt of days it took before another day was warmer than that day, if theres none set to 0 instead

Brute force we iterate through each array for for each indice we're at 
we have another loop that checks for future temperatures and compares
issue is that with this double loops its o(n^2)

Better solution: we use a stack: we add elements into the stack as a tuple (temperature, indice) and we can compare our current temperature
with the top of the stack, if the current temp is higher, pop the top of the stack and find the days they are apart curr i - tuple indice
continue until the current temperature is <= top of stack or if stack is empty
"""
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        res = [0] * len(temperatures)
        stack = []

        for i in range(len(temperatures)):

            if not stack or stack[-1][0] >= temperatures[i]:
                stack.append((temperatures[i], i))
            
            else:
                while(stack and temperatures[i] > stack[-1][0]):
                    top = stack.pop()
                    res[top[1]] = i - top[1]
            
            stack.append((temperatures[i], i))

        return res


