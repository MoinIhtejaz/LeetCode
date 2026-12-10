class Solution(object):
    def minWindow(self, s, t):
        countT , window = {} , {}

        for c in t:
            countT[c] = 1 + countT.get(c,0)
            #this makes the countT hashmap, this is unchanged

        have, need = 0, len(countT)
        res , resLen = [-1 , -1], float ("infinity")
        l = 0
        for r in range(len(s)):
            c = s[r]
            window[c] = 1 + window.get(c, 0)
            # builds the window hashmap

            if c in countT and window[c] == countT[c]:
                have += 1
            while have == need:
                # when window = countT, we try to shorten the length of the window
                if (r-l +1) < resLen:
                    res = [l,r]
                    resLen = (r-l+1)
                window[s[l]] -= 1
                if s[l] in countT and window[s[l]] < countT[s[l]]:
                    have = have -1
                l = l+1

        l,r = res
        return s[l:r+1] if resLen != float ("infinity") else ""
