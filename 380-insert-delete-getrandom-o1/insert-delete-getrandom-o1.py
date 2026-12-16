import random

class RandomizedSet(object):

    def __init__(self):
        self.numMap = {}  #initialising a hasmap for O(1), inclusion exclusion checks
        self.numList = [] #list for the O(1) remove operation
        
        ''' {1.     2.     3.      4. }
             |      |      |        |
            [1      2      3       4] '''
        

    def insert(self, val):
        result = val in self.numMap

        if result is False: # doesnot exist
            self.numMap[val] = len(self.numList) # adding element and correcting the hased index
            self.numList.append(val) # adding val to the end of the list
            return True
        else:
            return False

        
 
    def remove(self, val):
        res = val in self.numMap 
        if res is True :
            #exists 
            index = self.numMap [val] # get the index of the list 
            #edit the list 
            temp = self.numList [index]
            last  = self.numList[-1]
            self.numList [index] = self.numList [-1]
            self.numList[-1] = temp

            self.numMap[last] = index
            #removing from the hasmap and list
            self.numList.pop()
            self.numMap.pop(val)
            return True #remove successful

        else:

            return False


    def getRandom(self):
        if len(self.numList) ==0:
            return False
            #there is nothing to return 
        else:
            number = random.choice(self.numList)
            return number
    
        
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()