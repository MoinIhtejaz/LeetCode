class Solution(object):
    def frequencySort(self, nums):
        numMap = {}
        for i in nums:
            numMap[i] = 1 + numMap.get(i, 0)

        buckets = [[] for _ in range(len(nums) + 1)]   # index = frequency
        for v in range(100, -101, -1):                  # values high -> low
            if v in numMap:
                buckets[numMap[v]].append(v)

        output = []
        for freq in range(1, len(buckets)):             # frequency low -> high
            for v in buckets[freq]:
                output.extend([v] * freq)
        return output
