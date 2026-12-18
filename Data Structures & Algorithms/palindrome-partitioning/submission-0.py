class Solution:
    def partition(self, s: str) -> List[List[str]]:
        partitions = []
    
        # track all palindromes
        n = len(s) 
        table = [[False] * n for _ in range(n)]

        for i in range(n - 1, -1, -1):
            for j in range(0, n):
                if j > i + 1:
                    table[i][j] = s[i] == s[j] and table[i + 1][j - 1]
                elif i == j or i + 1 == j: 
                    table[i][j] = s[i] == s[j]
        
        def findPartitions(par: List[str], i: int, j: int, substring: str):                
            substring += s[j]

            if j == len(s) - 1:
                if table[i][j]:
                    par.append(substring)
                    partitions.append(par.copy())
                    par.pop()
                return

            # cut here
            if table[i][j]:
                par.append(substring)
                findPartitions(par, j + 1, j + 1, "")
                par.pop()

            # does not cut
            findPartitions(par, i, j + 1, substring)
        
        findPartitions([], 0, 0, "")
        return partitions
        

                
                