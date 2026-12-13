class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        numMap = {}
        for i in range(len(nums)):
            numMap[nums[i]] = i
        diff = 0
        for j in range(len(nums)):
            diff = target - nums[j]
            if diff in numMap and numMap[diff] != j:
                return [j, numMap[diff]]

        