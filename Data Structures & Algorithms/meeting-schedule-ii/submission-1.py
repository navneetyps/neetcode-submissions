"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        max_number = max(interval.end for interval in intervals)
        calendar = [0] * (max_number + 1)
        for interval in intervals:
            calendar[interval.start] += 1
            calendar[interval.end] -= 1
        sum = 0
        max_sum = 0
        for date in calendar:
            sum+=date
            max_sum = max(sum,max_sum)
        return max_sum