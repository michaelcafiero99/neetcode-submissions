class MinStack:

    def __init__(self):
        self.stack = []

        # track the current minimum at the point in time 
        self.minimum_tracker = []
        
    def push(self, val: int) -> None:
        # add a number to the top of the stack
        
        self.stack.append(val)
        if len(self.minimum_tracker) == 0:
            self.minimum_tracker.append(val)
        else:
            new_min = min(self.minimum_tracker[-1],val)
            self.minimum_tracker.append(new_min)


    def pop(self) -> None:
        self.stack.pop()
        self.minimum_tracker.pop()
        

    def top(self) -> int:
        return self.stack[-1]
        

    def getMin(self) -> int:
       return self.minimum_tracker[-1]
        
