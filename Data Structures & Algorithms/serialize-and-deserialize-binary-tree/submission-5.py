# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if root == None:
            return " "
        if root.left == None and root.right == None:
            return str(root.val)
        
        s = str(root.val) 
        if root.left:
            left_s = self.serialize(root.left) 
        else: 
            left_s = " "
        
        if root.right:
            right_s = self.serialize(root.right)
        else:
            right_s = " "
        
        s = s + "(" + left_s + "," + right_s + ")"

        return s  
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == " ":
            return None
        
        def helper(start: int, end: int):
            nonlocal data
            if data[start] == " ":
                return None, start + 2
            value = ""
            for i in range(start, end):
                if data[i] == "(" or data[i] == "," or data[i] == ")":
                    start = i
                    break

                value += data[i]
                if i == end - 1:
                    return TreeNode(int(value)), end

            node = TreeNode(int(value))
            if data[start] == "," or data[start] == ")":
                return node, start + 1
            
            left_node, next_start = helper(start + 1, end)
            right_node, next_start = helper(next_start, end)
            node.right = right_node
            node.left = left_node
            
            return node, next_start + 1
        
        return helper(0, len(data))[0]





