class Solution(object):
    def candy(self, ratings):
        array = [1] * len(ratings)
        # Right sweep , comparing with the left elements
        for i in range(1, len(ratings)):
            if ratings[i] > ratings[i-1]:
                array[i] = array[i-1] + 1
        
        #left sweep, comparing with the right elements
        for i in range(len(ratings) - 2, -1, -1):
            if ratings[i] > ratings[i+1]:
                array[i] = max(array[i], array[i+1] + 1)
        return (sum(array))