class Solution:
    def euclidianDistance(self,point:List[int])-> int:
        return point[0] **2 + point[1]**2
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        pq = []
        for point in points:
            pq.append((-self.euclidianDistance(point),point)) 
        heapq.heapify(pq)
        while len(pq) !=k:
            _ = heapq.heappop(pq)
        return [point for _,point in pq]