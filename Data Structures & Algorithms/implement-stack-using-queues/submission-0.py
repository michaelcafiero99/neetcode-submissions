class MyStack:


# how to pop from the bottom of the queue? 
# when you push an element to the queue
# need to rotate the rest of the queue
# so need to pop the rest of the queue and insert it 
# add a --> a;  add b --> b , a; add c --> c, b , a; 




    def __init__(self):
        from collections import deque
        self.stack = deque() 
        # self.temporary_stack = Queue()
        

    def push(self, x: int) -> None:
        # insert the element
        self.stack.append(x)
        # move x to the front
        # for all the other elements in stack, pop and add them in the same order
        for i in range(len(self.stack)-1):
            self.stack.append(self.stack.popleft())
        

    def pop(self) -> int:
        return self.stack.popleft()
        

    def top(self) -> int:
        return self.stack[0]
        

    def empty(self) -> bool:
        return len(self.stack) == 0
        


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()