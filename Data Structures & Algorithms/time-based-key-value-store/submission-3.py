class TimeMap:

    def __init__(self):
        self.time_map = defaultdict(dict)
        self.timestamps = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map[key][timestamp] = value
        self.timestamps[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.time_map.keys():
            return ""
        timestamps = self.timestamps[key]
        index = self.upperbound(timestamps, timestamp)
        if index == 0:
            return ""
        return self.time_map[key][timestamps[index - 1]] 
    
    def upperbound(self, timestamps, target) -> int:
        left = 0
        right = len(timestamps)
        ret = right + 1

        while left < right: 
            middle = (left + right) // 2
            if int(timestamps[middle]) < target: 
                left = middle + 1
                ret = left
            elif int(timestamps[middle]) > target: 
                ret = middle
                right = middle
            else:
                ret = middle + 1
                break 

        return ret