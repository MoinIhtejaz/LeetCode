class Solution:
    def isValid(self, s) :
        closingMap = {')': '(', ']': '[', '}': '{'}
        stack = []
        for i in s:
            if i not in closingMap:
                stack.append(i)              # opening bracket
            else:
                if not stack:                # closer with nothing to match
                    return False
                popped = stack.pop()
                if closingMap[i] != popped:  # wrong type of bracket
                    return False
        return len(stack) == 0               # leftover openers mean invalid