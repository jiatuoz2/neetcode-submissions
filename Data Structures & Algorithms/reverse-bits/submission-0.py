class Solution:
    def reverseBits(self, n: int) -> int:
        ans = 0

        i = 31
        while n > 0:
            bit = n % 2 
            n //= 2
            ans += bit * 2**i
            i -= 1
        
        return ans