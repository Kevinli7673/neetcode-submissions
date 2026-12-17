"""
We're given a root of a binary tree, invert the tree and return the root

Brainstorming: So when we invert the tree, we're essentially flipping it around if it was a paper. how can we do this? What if we dfs so that we can reach the bottom of the tree and start flipping from there, then we recursively come back up and flip the tree and we should get the inverse tree

Idea: We Dfs all the way first, check if we have children if not we back up but if we have children we flip the two
"""
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        
        temp = root

        def dfs(root):

            if not root:
                return
            
            dfs(root.right)
            dfs(root.left)

            if root.right or root.left:
                temp = root.right
                root.right = root.left
                root.left = temp
            
        dfs(temp)
        return root