class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        total = sum(nums)
        if n == 1 or total % 2 == 1:
            return False

        grid = [[None] * (total // 2) for _ in range(2)]

        for i in range(total // 2):
            grid[0][i] = nums[0] == i + 1

        for i in range(1, n):
            r = i % 2
            ro = (r + 1) % 2
            for j in range(total // 2): 
                t = j - nums[i]
                if t < 0:
                    c1 = False
                else:
                    c1 = grid[ro][t]
                c2 = grid[ro][j] 

                grid[r][j] = c1 or c2
        
        return grid[r][total // 2 - 1]


        