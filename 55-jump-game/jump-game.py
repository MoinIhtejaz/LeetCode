class Solution(object):
    def canJump(self, nums):
        n= len(nums)
        window_end = 0. #the boundary of what we can reach with jumps so far
        farthest = 0 #best reach seen while scanning this window
        i = 0 
        while i <= window_end:
            farthest = max(farthest, i+nums[i]) # the which to choose" by reach, 
            if farthest >= n-1:
                return True
            if i == window_end:
                if farthest == window_end:
                    return False
                window_end = farthest
            i += 1
        return False

    
