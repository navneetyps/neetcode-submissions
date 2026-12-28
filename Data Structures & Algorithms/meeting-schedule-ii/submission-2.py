"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        intervals.sort(key=lambda x:x.start)
        meeting = []
        for interval in intervals:
            if meeting and meeting[0] <= interval.start:
                heapq.heappop(meeting)
            heapq.heappush(meeting,interval.end)
        return len(meeting)

        