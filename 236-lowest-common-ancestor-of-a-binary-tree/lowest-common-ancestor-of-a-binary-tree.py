# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        res = None

        def dfs(node):
            nonlocal res
            if not node or res:
                return 0
            summ = dfs(node.left) + dfs(node.right)
            if node is p:
                summ += 1
            if node is q:
                summ += 1
            if summ == 2 and res is None:
                res = node
            return summ
        dfs(root)

        return res
            
        