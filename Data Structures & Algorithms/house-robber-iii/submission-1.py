# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rob(self, root: Optional[TreeNode]) -> int:
        dp = {}

        def dfs(node): # (withNode, withoutNode)
            if not node:
                return (0, 0)

            l = dfs(node.left)
            r = dfs(node.right)

            withNode = node.val + l[1] + r[1]
            withoutNode = max(l) + max(r)

            return (withNode, withoutNode)
        
        return max(dfs(root))