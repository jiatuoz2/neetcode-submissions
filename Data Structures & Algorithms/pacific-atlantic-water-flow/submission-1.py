class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m = len(heights)
        n = len(heights[0])
        visited = [[[0, 0] for _ in range(n)] for _ in range(m)] 

        def dfs(heights, cell, ocean: int):
            nonlocal visited, m, n

            r, c = cell
            visited[r][c][ocean] = 1
            neighbors = [(r + 1, c), (r, c + 1), (r - 1, c), (r, c - 1)]
            for neighbor in neighbors:
                i, j = neighbor
                if i < 0 or i >= m or j < 0 or j >= n:
                    continue
                if visited[i][j][ocean]:
                    continue

                if heights[i][j] >= heights[r][c]:
                    dfs(heights, neighbor, ocean)
            
            return
        
        for i in range(m):
            for j in range(n):
                if i == 0 or j == 0:
                    if visited[i][j][0] == 0:
                        dfs(heights, (i, j), 0)
                if i == m - 1 or j == n - 1:
                    if visited[i][j][1] == 0:
                        dfs(heights, (i, j), 1)
        
        ans = []
        for i in range(m):
            for j in range(n):
                if visited[i][j][0] and visited[i][j][1]:
                    ans.append([i, j])
        
        return ans