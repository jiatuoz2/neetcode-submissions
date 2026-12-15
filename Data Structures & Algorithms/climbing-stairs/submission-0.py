class Solution:
    def climbStairs(self, n: int) -> int:
        table = [1, 2, 3]
        if n < 4:
            return table[n - 1]

        for i in range(4, n + 1):
            table[0] = table[1]
            table[1] = table[2]
            table[2] = table[0] + table[1]
        
        return table[2]