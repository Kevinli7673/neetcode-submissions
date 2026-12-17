"""
Returrn the depth of a binary tree, which is the amt of nodes along the longest path from root to the farthest leaf node

Brainstorming: What if we dfs and we keep track of the depth of the children: return 1 + max(left, right). This should keep track of the length of both children and also compare which children is longer
"""
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        
        def dfs(root):

            if not root:
                return 0
            
            return 1 + max(dfs(root.right), dfs(root.left))

        
        return dfs(root)