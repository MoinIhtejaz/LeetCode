class Solution(object):
    def jump(self, nums):
        res = 0 # tracks the number of jumps we are taking
        l=0
        r =0
        # starting and end pointer of a bucket

        while r < len(nums) - 1:
            farthest =0
            for i in range(l , r+1):
                farthest = max(farthest, i + nums[i])
            l = r+1
            r = farthest 
            res = res+ 1 # increments for each jump

        return res 
        