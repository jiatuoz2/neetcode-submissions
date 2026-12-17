class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        iteration = 2**n - 1
        res = defaultdict(int)
        nums.sort()

        while iteration >= 0:
            subset = []
            temp = iteration
            i = n - 1
            while temp > 0: 
                if temp % 2:
                    subset.insert(0, nums[i])
                temp //= 2
                i -= 1
            
            res[tuple(subset)] += 1
            iteration -= 1

        return list(map(lambda x: list(x), res.keys()))