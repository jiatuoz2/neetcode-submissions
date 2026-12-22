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
        def height(node: Optional[TreeNode]):
            if node.left == None and node.right == None:
                return (0, True)
            
            balanced = True
            h = 1
            right_h = left_h = -1
            if node.right != None:
                right_h, right_b = height(node.right)
                balanced = right_b and balanced
                h = max(h, right_h + 1)

            if node.left != None:
                left_h, left_b = height(node.left)     
                balanced = left_b and balanced     
                h = max(h, left_h + 1)     
            
            balanced = abs(left_h - right_h) <= 1 and balanced

            return (h, balanced)
        
        return height(root)[1]

