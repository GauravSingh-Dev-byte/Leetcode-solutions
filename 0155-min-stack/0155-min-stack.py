class MinStack(object):

    def __init__(self):
        self.stack=[]

    def push(self, value):
        if not self.stack:
            self.stack.append((value, value))
        else:
            self.stack.append((value, min(value, self.stack[-1][1])))
        """
        :type value: int
        :rtype: None
        """
        

    def pop(self):
        self.stack.pop()
        """
        :rtype: None
        """
        

    def top(self):
        return self.stack[-1][0]
        """
        :rtype: int
        """
        

    def getMin(self):
        return self.stack[-1][1]
        """
        :rtype: int
        """
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()