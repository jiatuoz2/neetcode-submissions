class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        last_loc = defaultdict(lambda: defaultdict(lambda: -1))
        recent_loc = defaultdict(lambda: -1)
        n = len(s)
        if n == 0:
            return 0

        for i in range(n):
            index = ord(s[i])
            last_loc[index][i] = recent_loc[index] 
            recent_loc[index] = i
        
        table = [1 for i in range(n)]
        ans = 1
        for i in range(1, n):
            index = ord(s[i])
            if last_loc[index][i] == -1 or last_loc[index][i] < i - table[i - 1]:
                table[i] = table[i - 1] + 1
            elif last_loc[index][i] >= i - table[i - 1]:
                table[i] = table[i - 1] - (last_loc[index][i] - (i - table[i - 1]))
            ans = max(ans, table[i])
        
        return ans

        
