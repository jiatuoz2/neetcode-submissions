class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        def lowerbound(numbers: List[int], target: int, left: int, right: int):
            res = right + 1
            
            while left <= right:
                middle = (left + right) // 2
                if numbers[middle] < target:
                    left = middle + 1
                elif numbers[middle] >= target:
                    right = middle - 1
                    res = middle
            return res

        i = 0
        j = len(numbers) - 1
        while i < j:
            current = numbers[i] + numbers[j]
            if current < target: 
                found = lowerbound(numbers, target - numbers[j], i + 1, j - 1)
                i = found
            elif current > target:
                found = lowerbound(numbers, target - numbers[i], i + 1, j - 1)
                if found == j:
                    j -= 1
                else:
                    j = found
            else:
                return [i + 1, j + 1]