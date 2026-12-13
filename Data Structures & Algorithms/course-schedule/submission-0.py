"""
We're given a integer called numCourses which is the total amt of courses im required to take and we're also given a array of prerequesites where each sublist contains two numbers
1st. the course
2nd. the prereq we have to take so we can take the 1st course

return true if we can finish all courses

Idea: How do we know that we can't finish all classes? If one class requires another classes however the other class requires this class
So this is a cycle, and what we can do is create a hashmap: class: prereq
At each element in prereq we check if the prereq exist in the hashmap if so check what is the prereq's prereq and if that is that same as our current class, we know theres a cycle and return False

Ok just realized the issue with this idea
We only check 1 class ahead instead of checking for a loop
What we can do instead is create the hashmap first 
Then loop at the beginning and put the key in a set and if we break out of the hashmap normally we know theres no loop 

Hmm another issue, a class can have multiple prereq so we need a way to 
check for multiple dfs paths

So we have to dfs for each prereq for a course and keep a set for each path, and delete the items in the set after each dfs path
"""

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Map each course to its prerequisites
        preMap = {i: [] for i in range(numCourses)}
        for crs, pre in prerequisites:
            preMap[crs].append(pre)

        # Store all courses along the current DFS path
        visiting = set()

        def dfs(crs):
            if crs in visiting:
                # Cycle detected
                return False
            if preMap[crs] == []:
                return True

            visiting.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            visiting.remove(crs)
            preMap[crs] = []
            return True

        for c in range(numCourses):
            if not dfs(c):
                return False
        return True

        