class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        if strs == [""]:
            return [[""]]

        res = defaultdict(list)
        for s in strs:
            count = [0]*26
            for c in s:
                count[ord(c) - ord("a")] = count[ord(c) - ord("a")] +1
            res[tuple(count)].append(s)
            #tuple becuase keys in a dictionary has to be immutable
        return res.values()