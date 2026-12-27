class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # first find the rotation
        def bs(nums: List[int]):
            left = 0
            right = len(nums) - 1
            ans = 0 

            while left <= right:
                middle = (left + right) // 2
                if nums[middle] < nums[0]:
                    right = middle - 1
                    ans = middle 
                elif nums[middle] >= nums[0]:
                    left = middle + 1
            
            return ans 
        
        # search for the target
        rotation = bs(nums)
        left = 0
        right = len(nums) - 1
        ans = -1 

        while left <= right:
            middle = (left + right) // 2
            middle_real = (middle + rotation) % len(nums) 

            if nums[middle_real] == target:
                return middle_real 
            elif nums[middle_real] < target:
                left = middle + 1
            else:
                right = middle - 1
        
        return ans