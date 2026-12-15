import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        count = len(stones)
        for i in range(count):
            stones[i] = -stones[i]
        heapq.heapify(stones)

        while count > 1:
            y = -heapq.heappop(stones)
            x = -heapq.heappop(stones)
            if x == y:
                count -= 2
            else:
                count -= 1
                y -= x
                heapq.heappush(stones, -y)

        if count == 0:
            return 0
        else:
            return -stones[0]
        