"""
We're given two inputs
1. n: the amt of nodes
2. edges: an array where each indice contains [a1, b1], representing a edge betweeen a1 and b1

And we want to return the number of connected nodes

Idea: Union find
we keep track of two things
the parent of each node and the rank of each node(how many nodes are the children of this node)

For each edge we want to find the parent of both node and if the parent are different we change the smaller ranked node to be have the the bigger node as the parent

Also to find the parent we will used path compression 
"""
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        parent = [i for i in range(n)]
        rank = [1] * n


        def find(n):
            res = n

            while res != parent[res]:
                parent[res] = parent[parent[res]]
                res = parent[res]
            
            return res

        def union(p1, p2):
            p1, p2 = find(p1), find(p2)

            if p1 == p2:
                return 0
            
            if rank[p1] > rank[p2]:
                parent[p1] = p2
                rank[p2] += rank[p1]
            else:
                parent[p2] = p1
                rank[p1] += rank[p2]

            return 1
        
        res = n
        for n1, n2 in edges:
            res -= union(n1, n2)
        
        return res



