# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def computeHeights(root):
            if root is None:
                return 0

            left = computeHeights(root.left)

            if left is False:
                return False

            right = computeHeights(root.right)

            if right is False:
                return False

            if (left - right) > 1 or (right-left) > 1:
                return False
            else:
                return 1 + max(left, right)



        return computeHeights(root) is not False







        
        