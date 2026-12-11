class Solution(object):
    def canConstruct(self, ransomNote, magazine):
        """
        :type ransomNote: str
        :type magazine: str
        :rtype: bool
        """
        r = {}
        m = {}

        for c in ransomNote :
            r[c]= 1+ r.get(c,0)

        for c in magazine:
            m[c] = 1 + m.get(c,0)

        construct = False
        #compare the 2 hashmaps
        for c in r:
            if c in m:
                if r[c] <= m[c]:
                    construct = True
                else:
                    construct = False
                    break
            else:
                construct = False
                break

        return construct 