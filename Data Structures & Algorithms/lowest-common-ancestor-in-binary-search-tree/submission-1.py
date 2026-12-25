# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        lowestAncestor = None

        def DFSHelper(node: TreeNode, p: TreeNode, q: TreeNode):
            nonlocal lowestAncestor
            if lowestAncestor is not None:
                return False, False
                
            if node == None:
                return (False, False)
            
            findP = findQ = False
            if node == p:
                findP = True
            elif node == q:
                findQ = True 
            
            leftFindP, leftFindQ = DFSHelper(node.left, p, q)
            rightFindP, rightFindQ = DFSHelper(node.right, p, q)

            findP = findP or leftFindP or rightFindP
            findQ = findQ or leftFindQ or rightFindQ

            if findP and findQ and lowestAncestor == None:
                lowestAncestor = node

            return findP, findQ
        
        DFSHelper(root, p, q)
        return lowestAncestor 
            