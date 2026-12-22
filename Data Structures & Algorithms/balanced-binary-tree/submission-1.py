# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root == None:
            return True
        ans = True
        
        def height(node: Optional[TreeNode]):
            nonlocal ans
            if not ans:
                return 0

            if node.left == None and node.right == None:
                return 0
            
            right_h = left_h = -1
            if node.right:
                right_h = height(node.right)

            if node.left:
                left_h = height(node.left)

            if abs(right_h - left_h) > 1:
                ans = False

            return max(right_h, left_h) + 1
        
        height(root)
        return ans

