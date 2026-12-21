class MinStack(object):

    def __init__(self):
        self.stack = []
        self.minStack = []

    def push(self, value):
        if len(self.minStack)>0:
            last_element = self.minStack[-1]
        else:
            last_element = value
        self.stack.append(value)
        if last_element > value:
            self.minStack.append(value)
        else:
            self.minStack.append(last_element)

    def pop(self):
        popped = self.stack.pop()
        popped1 = self.minStack.pop()

    def top(self):
        return self.stack[-1]
        

    def getMin(self):
        return self.minStack[len(self.minStack) -1 ]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()