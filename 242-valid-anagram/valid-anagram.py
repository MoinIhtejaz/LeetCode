class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        if len(s) != len(t):
            return False

        sMap = {}
        tMap = {}

        for i,j in zip(s,t):
            sMap[i] = 1+ sMap.get(i,0)
            tMap[j]= 1+ tMap.get(j,0)
        #2 hashmaps created

        if sMap ==tMap:
            return True
        else:
            return False
        