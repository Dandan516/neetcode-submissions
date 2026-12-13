class MinStack:

    def __init__(self):
        self.reg_stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.reg_stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)
        return

    def pop(self) -> None:
        if self.reg_stack.pop() == self.min_stack[-1]:
            self.min_stack.pop()

    def top(self) -> int:
        if self.reg_stack:
            return self.reg_stack[-1]

    def getMin(self) -> int:
        if self.min_stack:
            return self.min_stack[-1]
