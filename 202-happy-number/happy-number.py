class Solution(object):
    def isHappy(self, n):
        """
        :type n: int
        :rtype: bool
        """
        def sepNumbers(n):
            #seperate the numbsers into a list
            digits = [int(d) for d in str(n)]
            sum = 0
            for c in digits :
                sum = sum + c**2
            return sum 

        visit = {}
        while n not in visit:
            visit[n] = 1+ visit.get(n,0)
            if sepNumbers(n) == 1:
                return True
            n = sepNumbers(n)
            #takes the previous n and gives us the new n


        return False


        