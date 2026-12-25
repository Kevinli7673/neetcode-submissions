"""
Given n nodes 0 to n-1 and a list of of undirected edges, return if the edges makes up a valid tree

Brainstorming: We have to make sure that all the nodes are connected and there are no cycles. We can create a adjency list where its both directions. When we append value into key, we also want to do key into value. What we want to do is check from 0, is all the nodes connected. We dfs from beginning and keep track of all the nodes we've reached while also checking for a cycle. If we break out of the dfs and check that the nodes seen in that cycle is the same as n we return True. 
"""
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if n == 1:
            return True

        tree = {}
        cycle = set()
        seen = set()

        for i in range(n):
            tree[i] = []
        
        def dfs(parent, child):
            if tree[child] == []:
                return True
            if child in cycle:
                return False

            cycle.add(child)
            seen.add(child)

            for c in tree[child]:
                if c != parent:
                    if not dfs(child, c):
                        return False
            
            return True
            

        for i, j in edges:
            tree[i].append(j)
            tree[j].append(i)
        

        return dfs(-1, 0) and len(seen) == n