class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start,end = newInterval
        n = len(intervals)
        ans = []
        # left = bisect.bisect_left(start,intervals,key=lambda x:x[0])
        # right = bisect.bisect_left(end,intervals,key=lambda x:x[1])
        i = 0

        # Case 2: intervals having no overlap before new Interval
        while i<n and intervals[i][1] < start:
            ans.append(intervals[i])
            i+=1
        
        while i < n and intervals[i][0] <= end:
            start = min(intervals[i][0],start)
            end = max(intervals[i][1],end)
            i+=1
        ans.append([start,end])
        
        while i < n:
            ans.append(intervals[i])
            i+=1

        return ans 
                

        