"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
from heapq import *
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sort by start time
        # iterate through intervals
        # if empty add to heap, (end time)
        # compare start time of new interval to end time of earliest ending meeting
        heap = []
        intervals.sort(key = lambda x:x.start)

        for interval in intervals:
            heappush(heap, interval.end)
            if interval.start >= heap[0]:
                heappop(heap)

        return len(heap)

            






        