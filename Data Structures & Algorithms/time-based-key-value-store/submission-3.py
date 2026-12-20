from bisect import bisect_left

class TimeMap:

    def __init__(self):
        self.kv = defaultdict(list) # key -> [(val, ts)]

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.kv[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        values = self.kv.get(key)
        if not values:
            return ""
        index = self._search(values, timestamp)
        if index == -1:
            return ""
        return values[index][0]
        
    def _search(self, values, timestamp):
        l, r = 0, len(values)

        while l < r:
            mid = (l + r) // 2
            
            if timestamp < values[mid][1]:
                r = mid
            else:
                l = mid + 1
        
        return l - 1 




