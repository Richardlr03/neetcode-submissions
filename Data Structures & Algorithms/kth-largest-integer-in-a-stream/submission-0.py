import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.pq = nums
        for i in range(len(self.pq)):
            self.pq[i] = -self.pq[i]
        heapq.heapify(self.pq)

    def add(self, val: int) -> int:
        heapq.heappush(self.pq, -val)
        r = []
        for i in range(self.k):
            r.append(heapq.heappop(self.pq))
        ans = r[-1]
        for i in range(self.k):
            heapq.heappush(self.pq, r[i])
        return -ans
