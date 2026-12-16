from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        queue = deque()
        m = len(grid)
        n = len(grid[0])
        time = [[0] * n for _ in range(m)]

        def bfs(queue: deque(tuple), time: List[List[int]], grid: List[List[int]]):
            if len(queue) == 0:
                return

            front = queue.popleft()
            r, c = front
            t = time[r][c]
            for i in range(max(r - 1, 0), min(r + 2, m)):
                for j in range(max(c - 1, 0), min(c + 2, n)): 
                    if abs(i - r) + abs(j - c) == 1 and (grid[i][j] == 1 or (grid[i][j] == 2 and time[i][j] > t + 1)):
                        queue.append((i, j))
                        time[i][j] = t + 1
                        grid[i][j] = 2
            
            bfs(queue, time, grid)

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2 and time[i][j] == 0:
                    queue.append((i, j))
                    bfs(queue, time, grid)
        
        min_time = -1
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    return -1
                min_time = max(min_time, time[i][j])
        
        return min_time
            