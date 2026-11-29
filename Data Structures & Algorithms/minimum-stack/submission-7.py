"""
We're given a class MinStack to implement, push, pop, top which are pretty simple. However we have getMin which returns the minimum element in the stack. 
How to implement getMin: we can keep a array which each indice represents the minimum in the stack, updating each time push and pop is called
"""
class MinStack:

    def __init__(self):
        self.stack = []
        self.minstack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if not self.minstack:
            self.minstack.append(val)
        else:
            self.minstack.append(min(self.minstack[-1], val))

    def pop(self) -> None:
        self.stack.pop()
        self.minstack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minstack[-1]
