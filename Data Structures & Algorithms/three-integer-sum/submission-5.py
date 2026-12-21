class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        res = []
        nums.sort()

        for k in range(n):
            if nums[k] > 0: 
                break
            if k > 0 and nums[k] == nums[k - 1]:
                continue
            i = k + 1
            j = n - 1
            while i < j: 
                if i > k + 1 and nums[i] == nums[i - 1]:
                    i += 1
                    continue
                if j < n - 1 and nums[j] == nums[j + 1]:
                    j -= 1
                    continue
                current = nums[i] + nums[j]
                if current < -nums[k]:
                    i += 1
                elif current > -nums[k]:
                    j -= 1
                else:
                    res.append([nums[k], nums[i], nums[j]])
                    i += 1
                    j -= 1

        return res
            
            