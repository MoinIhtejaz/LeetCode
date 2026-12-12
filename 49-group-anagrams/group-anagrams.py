class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        if strs == [""]:
            return [[""]]
        res = defaultdict(list)
        #means every single key of the dictionary will take a list 
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] = count[ord(c) - ord("a")] +1
                #0 positions flipped to 1 now
            res[tuple(count)].append(s)

        return res.values()