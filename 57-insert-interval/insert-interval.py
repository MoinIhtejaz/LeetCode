class Solution(object):
    def insert(self, intervals, newInterval):
        """
        :type intervals: List[List[int]]
        :type newInterval: List[int]
        :rtype: List[List[int]]
        """
        #intervals is non overlapping
        #sorted in ascending order
        #goal is to merge newInterval into intervals

        #creating the inserted array 
        for i in range(len(intervals)):
            if newInterval[0] < intervals[i][0]:
                intervals.insert(i, newInterval)
                break
        else:
            
            intervals.append(newInterval)

        res = []
        i = 0
        length = len(intervals)
        while i < length - 1:
            if intervals[i][1] >= intervals[i+1][0]:
                #overlap exists
                intervals[i+1] = intervals[i][0], max(intervals[i][1], intervals[i+1][1])
            else:
                res.append(intervals[i])
            i += 1
        #handle the edge case, append the absolutely last element

        if len(intervals) >= 1:
            res.append(intervals[-1])
        return res