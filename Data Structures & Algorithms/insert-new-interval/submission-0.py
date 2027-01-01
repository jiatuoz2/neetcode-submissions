class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        if len(intervals) == 0:
            return [newInterval]

        def bs(intervals: List[List[int]], value: int, lowerBound = True):
            left = 0
            right = len(intervals) - 1
            ans = right + 1

            while left <= right:
                middle = (left + right) // 2
                if intervals[middle][0] < value:
                    left = middle + 1
                elif intervals[middle][0] > value:
                    right = middle - 1
                    ans = middle 
                else:
                    if lowerBound:
                        ans = middle
                        right = middle - 1
                    else:
                        left = middle + 1
                
            return ans 
        
        i = bs(intervals, newInterval[0])
        j = bs(intervals, newInterval[1], False)

        merged = [newInterval[0], newInterval[1]]
        l = i
        r = j - 1

        if i > 0 and intervals[i - 1][1] >= newInterval[0]:
            l = i - 1
        
        for k in range(r, l - 1, -1):
            # check overlap 
            if intervals[k][0] <= merged[1]:
                merged[1] = max(intervals[k][1], merged[1])
            if intervals[k][1] >= merged[0]:
                merged[0] = min(merged[0], intervals[k][0])
            intervals.pop(k)
        
        intervals.insert(l, merged)
        
        return intervals

            