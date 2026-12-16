class Solution:
    def findMin(self, nums: List[int]) -> int:
        def binary_search(nums: List[int]):
            smallest = 0
            largest = len(nums) - 1
            res = 0

            while smallest <= largest:
                middle = (smallest + largest) // 2
                if nums[middle] < nums[0]:
                    largest = middle
                    res = middle
                elif nums[middle] >= nums[0]:
                    smallest = middle + 1
                    res = middle + 1
                    if nums[middle] > nums[middle + 1]:
                        return res

        if nums[len(nums) - 1] >= nums[0]:
            return nums[0]                
        rotation = binary_search(nums)
        return nums[rotation]