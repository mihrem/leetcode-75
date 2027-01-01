import heapq

class SmallestInfiniteSet:

    def __init__(self):
        self.next_num = 1
        self.heap = []
        self.present = set()

    def popSmallest(self):
        if self.heap:
            num = heapq.heappop(self.heap)
            self.present.remove(num)
            return num

        num = self.next_num
        self.next_num += 1
        return num

    def addBack(self, num):
        if num < self.next_num and num not in self.present:
            heapq.heappush(self.heap, num)
            self.present.add(num)
# Your SmallestInfiniteSet object will be instantiated and called as such:
# obj = SmallestInfiniteSet()
# param_1 = obj.popSmallest()
# obj.addBack(num)