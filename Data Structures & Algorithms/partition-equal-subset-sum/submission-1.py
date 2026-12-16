class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)
        total = sum(nums)
        if total % 2 == 1:
            return False

        def helper(n: int, target: int, nums: List[int], grid: List[List]):
            if grid[n - 1][target - 1] != None:
                return grid[n - 1][target - 1]
            
            if n == 1:
                grid[0][target - 1] = nums[0] == target
                return grid[0][target - 1]
            
            t = target - nums[n - 1]
            if t <= 0:
                c1 = False
            else:
                if grid[n - 2][t - 1] != None:
                    c1 = grid[n - 2][t - 1]
                else:
                    c1 = helper(n - 1, t, nums, grid)
            
            if grid[n - 2][target - 1] != None:
                c2 = grid[n - 2][target - 1]
            else:
                c2 = helper(n - 1, target, nums, grid)
            
            grid[n - 1][target - 1] = c1 or c2

            return grid[n - 1][target - 1]

        grid = [[None] * (total // 2) for _ in range(n)]

        return helper(n, total // 2, nums, grid)


        