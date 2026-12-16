class TimeMap:

    def __init__(self):
        self.storage = {}
        self.history = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.storage[(key, timestamp)] = value
        self.history.setdefault(key, []).append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.history or timestamp < self.history[key][0]:
            return ""
        elif (key, timestamp) not in self.storage:
            curr_hist = self.history[key]
            l = 0
            r = len(curr_hist)-1
            while l <= r:
                m = (l+r)//2
                if timestamp < curr_hist[m]:
                    r = m - 1
                elif timestamp > curr_hist[m]:
                    l = m + 1
                else:
                    return self.storage[(key, timestamp)]
            else:
                if timestamp < curr_hist[m]:
                    return self.storage[(key, curr_hist[m-1])]
                else:
                    return self.storage[(key, curr_hist[m])]
        else:
            return self.storage[(key, timestamp)]
