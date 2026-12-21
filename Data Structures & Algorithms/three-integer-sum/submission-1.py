class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = defaultdict(int)
        nums.sort()

        for k in range(n):
            i = 0
            j = n - 1
            while i < j: 
                if i == k:
                    i += 1
                    continue
                if j == k:
                    j -= 1
                    continue

                current = nums[i] + nums[j]
                if current < -nums[k]:
                    i += 1
                elif current > -nums[k]:
                    j -= 1
                else:
                    res[tuple(sorted((nums[i], nums[j], nums[k])))] += 1
                    i += 1
                    j -= 1

        return list(res.keys())
            
            