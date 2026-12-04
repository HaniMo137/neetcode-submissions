class TimeMap:
    
    def __init__(self):
        self.store = {}
        self.times = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store :
            self.store[key] = {timestamp : value}
            self.times[key] = [timestamp]
        else :
            self.store[key][timestamp] = value
            self.times[key].append(timestamp)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.times:
            return ""
        if timestamp in self.times[key] :
            return self.store[key][timestamp]
        if timestamp < self.times[key][0]:
            return ""
        i, j = 0, len(self.times[key])-1
        while i < j+1:
            m = (i+j)//2 
            if self.times[key][m] > timestamp :
                j = m - 1
            elif self.times[key][j] < timestamp: 
                break
            else :
                i = m+1
        
        return self.store[key][self.times[key][j]]

        
