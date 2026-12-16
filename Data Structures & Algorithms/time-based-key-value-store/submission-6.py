class TimeMap:

    def __init__(self):
        self.storage = {}
        self.history = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.storage[(key, timestamp)] = value
        self.history.setdefault(key, []).append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        # print(self.storage, self.history)
        if not self.storage or key not in self.history or timestamp < self.history[key][0]:
            return ""
        elif (key, timestamp) not in self.storage:
            l = 0
            r = len(self.history[key])-1
            while l <= r:
                m = (l+r)//2
                if timestamp < self.history[key][m]:
                    r = m - 1
                elif timestamp > self.history[key][m]:
                    l = m + 1
                else:
                    return self.storage[(key, timestamp)]
            else:
                if timestamp < self.history[key][m]:
                    return self.storage[(key, self.history[key][m-1])]
                else:
                    return self.storage[(key, self.history[key][m])]
        else:
            return self.storage[(key, timestamp)]
