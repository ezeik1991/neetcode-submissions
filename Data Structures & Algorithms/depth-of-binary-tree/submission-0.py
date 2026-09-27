# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        res = [0]
        def dfs (l, root):
            if not root:
                if l > res[0]:
                    res[0] = l
                return
            dfs(l + 1, root.left)
            dfs(l + 1, root.right)
        dfs(0, root)
        return res[0]