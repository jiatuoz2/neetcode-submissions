class Solution:
    def jump(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return 0
            
        jump = 0
        destination = nums[0]
        next_destination = destination

        for i in range(len(nums)):
            if destination >= len(nums) - 1:
                return jump + 1    

            new_destination = nums[i] + i
            next_destination = max(new_destination, next_destination)

            if i == destination:
                destination = next_destination 
                jump += 1         
            