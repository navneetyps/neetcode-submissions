class Solution:
    def euclidianDistance(self,point:List[int])-> int:
        return point[0] * point[0] + point[1] * point[1]
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        for i,point in enumerate(points):
            heapq.heappush(pq,(-self.euclidianDistance(point),point))
            if i >= k:
                _ = heapq.heappop(pq)
        return [point for _,point in pq]