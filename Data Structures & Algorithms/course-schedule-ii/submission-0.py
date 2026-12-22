"""
Given numCourses: amt of courses and prerquisites: a array where each element contains another array [a1, b1] where b1 is the prereq of a1, return a possible order of class we can take, if all classes can't be taken we return a empty array.

Brainstorming: We will implement a hashmap where the key is the class we're trying to take and the values are prereqs (stored as a array)

When we're running through the hashmap, following a path we will add the class to the course order (return array), the moment we find a loop we will return a empty array
"""
class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        
        res = []
        dfsseen = set()
        finalseen = set()

        courses = {}

        for i in range(numCourses):
            courses[i] = []
        
        for c, p in prerequisites:
            courses[c].append(p)
        
        def dfs(c):
            nonlocal res
            
            if c in finalseen:
                return True
            if c in dfsseen:
                return False

            dfsseen.add(c)
            
            for prereq in courses[c]:
                if not dfs(prereq):
                    return False
            
            finalseen.add(c)
            res.append(c)
            dfsseen.remove(c)
            return True

        for c in courses:
            if c not in finalseen:
                if not dfs(c):
                    return []
        
        return res
        