class Solution:
    def euclidianDistance(self,point:List[int])-> int:
        return point[0] * point[0] + point[1] * point[1]
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        for point in points:
            heapq.heappush(pq,(-self.euclidianDistance(point),point))
        while len(pq) !=k:
            _ = heapq.heappop(pq)
        return [point for _,point in pq]