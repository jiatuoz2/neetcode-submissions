# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def checkBST(node: Optional[TreeNode]):
            if node.left == None and node.right == None:
                return (True, node.val, node.val)
            
            valid = True
            left_max = None
            left_min = None
            right_min = None
            right_max = None
            if node.left != None:
                left_valid, left_min, left_max = checkBST(node.left)
                valid = valid and left_valid
            
            if node.right != None:
                right_valid, right_min, right_max = checkBST(node.right)
                valid = valid and right_valid
            
            if valid:
                if left_max != None and left_max >= node.val or right_min != None and right_min <= node.val:
                    return (False, None, None)
                else:                        
                    return (True, min(left_min, node.val) if left_min is not None else node.val, max(right_max, node.val) if right_max is not None else node.val)
            else:
                return (False, None, None) 
        
        return checkBST(root)[0]

            
