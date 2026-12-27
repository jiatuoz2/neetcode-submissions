# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p == None and q == None:
            return True 
        if (p == None and q != None) or (p != None and q == None) or (p.val != q.val):
            return False

        sameLeft = self.isSameTree(p.left, q.left)
        if not sameLeft:
            return False
        sameRight = self.isSameTree(p.right, q.right)
        if not sameRight:
            return False
        
        return True 


        
