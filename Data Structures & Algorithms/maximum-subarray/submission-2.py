class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]
        nums.insert(0, 0)
        
        ans = nums[len(nums) - 1] - nums[0] 
        smallest = nums[0]
        for i in range(1, len(nums)):
            # suppose nums[i] is the end point
            ans = max(nums[i] - smallest, ans)
            smallest = min(nums[i], smallest)

        return ans