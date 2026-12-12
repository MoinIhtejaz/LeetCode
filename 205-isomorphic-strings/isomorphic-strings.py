class Solution(object):
    def isIsomorphic(self, s, t):
        if len(s) != len(t):
            return False
        mapS = {}

        for i in range(len(s)):
            if s[i] in mapS:
                if mapS[s[i]] != t[i]:
                    return False
            else:
                
                mapS[s[i]] = t[i]


        mapT = {}
        for j in range(len(s)):
            if t[j] in mapT:
                if mapT[t[j]] != s[j]:
                    return False
            else:
                mapT[t[j]] = s[j]

        return True