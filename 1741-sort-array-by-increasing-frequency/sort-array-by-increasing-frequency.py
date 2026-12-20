class Solution(object):
    def frequencySort(self, nums):
        numMap = {}
        for i in nums:
            numMap[i] = 1 + numMap.get(i,0)
        numMap_sorted = sorted(numMap.items(), key=lambda kv: (kv[1], -kv[0]))
        output = []
        for num, count in numMap_sorted:
            for j in range(count):
                output.append(num)
        return output