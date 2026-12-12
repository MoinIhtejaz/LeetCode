class Solution(object):
    def wordPattern(self, pattern, s):
        """
        :type pattern: str
        :type s: str
        :rtype: bool
        """
        #s is the string
        space_list =[]
        space_list = s.split(" ")
        p = pattern 

        if len(p) != len(space_list):
            return False

        #checking one way 
        pMap = {}
        for i in range(len(p)):
            if p[i] in pMap :
                if pMap [p[i]] != space_list [i]:
                    return False
            else:
                pMap[p[i]] = space_list[i]

        #checking reverse direction for bijection
        sMap = {}
        for i in range(len(p)):
            if space_list[i] in sMap:
                if sMap [space_list[i]] != p[i]:
                    return False
            else:
                sMap[space_list[i]] = p[i]

        return True