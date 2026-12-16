class Solution(object):
    def findMinArrowShots(self, points):
        """
        :type points: List[List[int]]
        :rtype: int
        """
        #A shot arrow keeps traveling up infinitely, bursting any balloons in its path.
        i = 0
        length = len(points)
        res = []
        #sorting the points list 
        points.sort(key = lambda i : i[0])
        while i < length -1 :
            if points[i][1] >= points[i+1][0]:
                #overlap exists
                points[i+1] = points[i][0], min(points[i][1], points[i+1][1])
            else:
                res.append(points[i])
            i += 1
        res.append(points[-1])
        arrows = len(res)
        return arrows