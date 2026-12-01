from collections import defaultdict
class TimeMap:
    def __init__(self):
        store = defaultdict(list)
        self.store = store

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        entries = self.store[key]
        best = ""
        left = 0
        right = len(entries) -1

        while left <= right:
            mid = (left + right) // 2
            value, ts = entries[mid]
            if ts <= timestamp:
                best = value
                left = mid +1
            else:
                right = mid -1
        return best
            

