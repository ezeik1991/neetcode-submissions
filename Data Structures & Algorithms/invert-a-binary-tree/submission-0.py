# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        res = root
        def swap_left_right(root: Optional[TreeNode]):
            if not root:
                return
            root.left, root.right = root.right, root. left
            swap_left_right(root.left)
            swap_left_right(root.right)
        swap_left_right(root)
        return res
        