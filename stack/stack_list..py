class Stack:
    def __init__(self):
        self.list = []
    
    def is_empty(self):
        return len(self.list)==0
    
    def push(self,data):
        self.list.append(data)
    
    def pop(self):
        if not self.is_empty():
            return self.list.pop()
    def peek(self):
        if not self.is_empty():
            return self.list[-1]
    def size(self):
        return len(self.list)
    
    def print(self):
        if not self.is_empty():
            for data in self.list:
                print(data,end=" ")
    
stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

print("pop",stack.pop())

stack.print()
print()
print(stack.peek())
print(stack.size())