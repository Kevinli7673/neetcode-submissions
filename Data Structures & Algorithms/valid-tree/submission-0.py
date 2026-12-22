"""
Given n nodes from 0 to n - 1 and a list of nondirected edges, find out of the edges make up a valid tree
valid tree:
all nodes are connected
no cycles

Brainstorm: This question has us checking if the graph built from the edges has any cycles or any node thats not connected to anything: 
We can build a agency list in both direction -> key : value then value: key, make sure we don't return back to parent 

"""
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) > (n - 1):
            return False

        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        visit = set()
        def dfs(node, par):
            if node in visit:
                return False

            visit.add(node)
            for nei in adj[node]:
                if nei == par:
                    continue
                if not dfs(nei, node):
                    return False
            return True

        return dfs(0, -1) and len(visit) == n