import math

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = []
        for i in range(len(points)):
            point = points[i]
            distance = math.sqrt(point[0]**2 + point[1]**2)
            distances.append((distance, i))
        
        distances.sort()
        res = []
        for i in range(k):
            res.append(points[distances[i][1]])
        
        return res