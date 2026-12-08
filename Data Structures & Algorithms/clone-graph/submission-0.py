"""
Given the head of an node, return a direct copy of the adjencency list where the children is a list of all the nodes it points to

Idea: We use a hashmap to help with our creation of new adjecency list
However the main idea is that we dfs() for each children, check if that 
node is in the hashmap, point it to the node if it exist if not we create it 
if the node exist in the hashmap alr we return that node
"""
"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        oldToNew = {}

        def dfs(node):
            if not node:
                return None

            if node in oldToNew:
                return oldToNew[node]
            
            temp = Node()
            temp.val = node.val

            oldToNew[node] = temp

            for children in node.neighbors:
                temp.neighbors.append(dfs(children))

            return temp

        return dfs(node)

