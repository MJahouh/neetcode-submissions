# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        

        def dfs(root, root2):
            if not root and not root2:
                return True
            elif root and not root2:
                return False
            elif not root and root2:
                return False

            if root.val == root2.val:
                left = dfs(root.left, root2.left)
                right = dfs(root.right, root2.right)
                return right and left
            else:
                return False

        return dfs(p, q)