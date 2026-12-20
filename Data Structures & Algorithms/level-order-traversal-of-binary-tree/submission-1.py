# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        queue = deque()
        if root == None:
            return []
        queue.append((root, 0))

        sublist = []
        while len(queue):
            front, level = queue.popleft()
            if level > len(res):
                res.append(sublist)
                sublist = []
            sublist.append(front.val)

            if front.left:
                queue.append((front.left, level + 1))
            if front.right:
                queue.append((front.right, level + 1))
        
        res.append(sublist)
        
        return res
