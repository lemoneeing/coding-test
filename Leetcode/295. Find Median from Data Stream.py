import bisect

class MedianFinder:

    def __init__(self):
        self.nums_len = 0
        self.nums = []
        

    def addNum(self, num: int) -> None:
        self.nums_len += 1
        bisect.insort(self.nums, num)

    def findMedian(self) -> float:
        mid = (self.nums_len-1)//2
        if self.nums_len % 2 == 1:
            return float(self.nums[mid])
        else:
            print(self.nums[mid:mid+1])
            return sum(self.nums[mid:mid+2])/2.0

###

import bisect

class MedianFinder:

    def __init__(self):
        self.nums_len = 0
        self.nums = []
        self.ans = 0.0
        

    def addNum(self, num: int) -> None:
        self.nums_len += 1
        bisect.insort(self.nums, num)


    def findMedian(self) -> float:
        mid = (self.nums_len-1)//2
        if self.nums_len % 2 == 1:
            return float(self.nums[mid])
        else:
            print(self.nums[mid:mid+1])
            return sum(self.nums[mid:mid+2])/2.0
        

# Your MedianFinder object will be instantiated and called as such:
obj = MedianFinder()
for i in range (1, 10):
    obj.addNum(i)
param_2 = obj.findMedian()
print(param_2)