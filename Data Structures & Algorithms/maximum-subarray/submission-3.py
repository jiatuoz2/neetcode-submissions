class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        nums.insert(0, 0)
        ans = nums[1] 
        smallest = nums[0]
        for i in range(1, len(nums)):
            nums[i] += nums[i - 1]

            # suppose nums[i] is the end point
            ans = max(nums[i] - smallest, ans)
            smallest = min(nums[i], smallest)

        return ans