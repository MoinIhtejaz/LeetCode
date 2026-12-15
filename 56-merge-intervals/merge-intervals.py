class Solution(object):
    def merge(self, intervals):
        """
        :type intervals: List[List[int]]
        :rtype: List[List[int]]
        """
        intervals.sort(key = lambda  i : i[0])
        i = 0
        length  = len(intervals)
        res = []
        while i < length -1  :
            if intervals[i][1] >= intervals[i+1][0]:
                #overlap exists
                intervals[i+1] = intervals[i][0], max(intervals[i][1], intervals[i+1][1])
            else:
                res.append([intervals[i][0], intervals[i][1]])
            i = i+1
        res.append(intervals[-1])
        return res
