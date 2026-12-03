# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        def valid(low, node, high):
            if not node:
                return True
            return (
                (low < node.val < high)
                and valid(low, node.left, node.val)
                and valid(node.val, node.right, high)
            )

        return valid(float("-inf"), root, float("inf"))
