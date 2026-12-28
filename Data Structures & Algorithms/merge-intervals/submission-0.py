class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x:x[0])
        n = len(intervals)
        i = 0
        ans = []
        temp_interval = []
        while i<n-1:
            if intervals[i][1] < intervals[i+1][0]:
                ans.append(intervals[i])
            else:
                intervals[i+1][0] = min(intervals[i+1][0],intervals[i][0])
                intervals[i+1][1] = max(intervals[i+1][1],intervals[i][1])
            i+=1
        ans.append(intervals[-1])
        return ans


            