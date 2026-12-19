class Solution:
    def isValid(self, s) :
        hashMap = {')':'(', ']':'[', '}':'{'}
        stack = []
        for i in s:
            if i not in hashMap:
                #opening bracket
                stack.append(i)
            else:
                if len(stack) ==0:
                    return False
                else:
                    popped = stack.pop()
                    if hashMap[i] != popped:
                        return False
        if len(stack) != 0:
            return False
        else:
            return True