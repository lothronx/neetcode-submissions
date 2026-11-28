class MinStack:

    def __init__(self):
        self.stack = []
        self.minStack = []

        
    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.minStack or self.minStack[-1] >= value:
            self.minStack.append(value)
        else:
            self.minStack.append(self.minStack[-1])
        
    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()

    def top(self) -> int:
        if not self.stack:
            return None
        return self.stack[-1]
        
    def getMin(self) -> int:
        if not self.stack:
            return None
        return self.minStack[-1]
        


# Your MinStack object will be instantiated and called as such:
# obj = MinStack()
# obj.push(value)
# obj.pop()
# param_3 = obj.top()
# param_4 = obj.getMin()