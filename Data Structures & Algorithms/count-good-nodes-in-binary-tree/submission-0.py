# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def dfs(node, biggest):
            if not node:
                return 0
            
            good = 1 if node.val >= biggest else 0
            new_biggest = max(biggest,node.val)

            left = dfs(node.left, new_biggest)
            right = dfs(node.right, new_biggest)
            return good + left + right

        return dfs(root, root.val)
