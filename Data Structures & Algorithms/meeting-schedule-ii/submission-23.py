"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        events = []
        for i in range(len(intervals)):
            events.append(((intervals[i].start), +1))
            events.append(((intervals[i].end), -1))
        events.sort()

        curRooms = 0
        curMax = 0
        for time, change in events:
            curRooms += change
            curMax = max(curMax, curRooms)
        return curMax



        