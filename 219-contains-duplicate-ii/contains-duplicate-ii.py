from collections import defaultdict
class Solution(object):
    def containsNearbyDuplicate(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: bool
        """
        numMap = defaultdict(list)
        #creating the hashTable
        for i in range(len(nums)):
            numMap[nums[i]].append(i)
        
        for c in numMap:
            if len(numMap[c]) >= 2:
                
                array = numMap[c]
                
                
                for i in range(len(array)-1):
                    if array[i+1] - array[i] <= k:
                        return True

        return False
        