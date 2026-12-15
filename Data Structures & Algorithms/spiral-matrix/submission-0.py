class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        m = len(matrix)
        n = len(matrix[0])
        top = 0
        bottom = m
        left = 0
        right = n
        res = []

        while len(res) < m * n:
            # top 
            for i in range(left, right):
                res.append(matrix[top][i])
            top += 1

            if len(res) == m * n:
                break 

            # right
            for i in range(top, bottom):
                res.append(matrix[i][right - 1])
            right -= 1

            if len(res) == m * n:
                break 

            # bottom
            for i in range(right - 1, left - 1, -1):
                res.append(matrix[bottom - 1][i])
            bottom -= 1

            if len(res) == m * n:
                break 

            # left
            for i in range(bottom - 1, top - 1, -1):
                res.append(matrix[i][left])
            left += 1
    
        return res
