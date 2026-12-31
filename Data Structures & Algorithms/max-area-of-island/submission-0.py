class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0]) 
        explored = [[0] * n for _ in range(m)]
        max_area = 0 

        def dfs(grid: List[List[int]], cell: Tuple):
            nonlocal m, n, explored

            stack = []
            stack.append(cell)
            explored[cell[0]][cell[1]] = 1
            area = 0
            
            while len(stack):
                top = stack[-1]
                stack.pop()
                area += 1

                r, c = top 
                neighbors = [(r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1)]
                for neighbor in neighbors:
                    if neighbor[0] < 0 or neighbor[0] >= m or neighbor[1] < 0 or neighbor[1] >= n: 
                        continue
                    if grid[neighbor[0]][neighbor[1]] == 0 or explored[neighbor[0]][neighbor[1]] == 1:
                        continue
                    
                    stack.append(neighbor) 
                    explored[neighbor[0]][neighbor[1]] = 1
            
            return area
        
        for i in range(m):
            for j in range(n):
                if explored[i][j] == 1:
                    continue
                if grid[i][j] == 1:
                    area = dfs(grid, (i, j))
                    max_area = max(area, max_area)
        
        return max_area 
