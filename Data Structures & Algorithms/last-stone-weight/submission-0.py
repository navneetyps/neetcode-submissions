class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        pq = []
        for stone in stones:
            heapq.heappush(pq,-stone)
        while pq:
            if len(pq) == 1:
                return -pq[0]
            x = -heapq.heappop(pq)
            y = -heapq.heappop(pq)
            if abs(x - y) > 0:
                heapq.heappush(pq,-abs(x-y))
        return 0