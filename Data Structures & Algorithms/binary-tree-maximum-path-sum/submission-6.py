# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        res = root.val

        def dfs(node):
            nonlocal res
            if not node:
                return 0

            l = max(dfs(node.left), 0)
            r = max(dfs(node.right), 0)

            res = max(res, node.val + r + l)
            return max(node.val + l, node.val + r)
        
        dfs(root)
        return res