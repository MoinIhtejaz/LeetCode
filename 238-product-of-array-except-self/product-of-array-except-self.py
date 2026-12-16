class Solution(object):
    def productExceptSelf(self, nums):
        prefix = [1]
        suffix = [1]
        '''example nums = [1,2,3,4]
        prefix = [1,1,2,6,12]'''

        ''' exaple nums = [1,2,3,4]
        suffix = [1,4,12,24,24]
        actual = [24,24, 12, 4, 1]'''

        #prefix array calculation
        for i in range(0 , len(nums)):
            prefix.append(prefix[len(prefix) - 1] * nums[i])

        #suffix calculation
        for i in range(len(nums)-1 , -1 , -1 ):
            #go reverse, but appending happens in front
            suffix.append(suffix[len(suffix) -1 ] * nums[i])
        suffix .reverse()

        final_array = []
        for i in range(len(nums)):
            final_array.append(prefix[i] * suffix[i+1])

        return final_array 

    