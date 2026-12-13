"""
We're given two inputs
1. n: the amt of nodes
2. edges: an array where each indice contains [a1, b1], representing a edge betweeen a1 and b1

And we want to return the number of connected nodes

Idea: How can we tell if edges are connected or if they're seperate?
We follow the parent to children, and check if the children leads to another node.

How can we do this in code: We start by creating a empty array where the key are the node 0 to n - 1
then we iterate through the edges and fill in the value which will be
the 2nd value in the sublist
Then we can dfs for each node(), adding a value into the set
Whenever a dfs ends we increase one to the result if our dfs didn't hit a value already in seen
But now another question arises: What if in the first example 3 also goes to 2 because in our current idea with dfs 4 would increase

The current implementation creates a one way traversal to each node, however this is an issues as new nodes can point to a node we already added to the map but that node doesn't point to the new node so it think its the end of the connected components
"""
class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        
        seen = set()
        res = 0

        hashmap = {}
        for i in range(n):
            hashmap[i] = []

        for i, j in edges:
            hashmap[i].append(j)
            hashmap[j].append(i)
        
        def dfs(node):
            if node in seen:
                return
            
            seen.add(node)

            for val in hashmap[node]:
                dfs(val)

        for val in hashmap:
            if val in seen:
                continue
            dfs(val)
            res += 1
        
        return res



