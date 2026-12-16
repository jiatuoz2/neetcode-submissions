class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        total = sum(nums)
        if total % 2 == 1:
            return False

        grid = [[None] * (total // 2) for _ in range(n)]

        for i in range(total // 2):
            grid[0][i] = nums[0] == i + 1

        for i in range(1, n):
            for j in range(total // 2): 
                t = j - nums[i]
                if t < 0:
                    c1 = False
                else:
                    c1 = grid[i - 1][t]
                c2 = grid[i - 1][j] 

                grid[i][j] = c1 or c2
        
        return grid[n - 1][total // 2 - 1]


        