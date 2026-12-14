class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        table = defaultdict(int)
        for num in nums: 
            table[num] += 1
            if table[num] >= 2:
                return True

        return False