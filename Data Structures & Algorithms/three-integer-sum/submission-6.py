class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = defaultdict(int)
        nums.sort()

        for k in range(n):
            if nums[k] > 0: 
                break
            if k > 0 and nums[k] == nums[k - 1]:
                continue
            i = k + 1
            j = n - 1
            while i < j: 
                current = nums[i] + nums[j]
                if current < -nums[k]:
                    i += 1
                elif current > -nums[k]:
                    j -= 1
                else:
                    res[(nums[k], nums[i], nums[j])] += 1
                    i += 1
                    j -= 1

        return list(res.keys())
            
            