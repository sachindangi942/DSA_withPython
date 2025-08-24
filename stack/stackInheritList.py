class Stack(list):

    def is_empty(self):
        return len(self) == 0

    def push(self, data):
        self.append(data)

    def pop(self):
        if not self.is_empty():
            return super().pop()

    def peek(self):
        if not self.is_empty():
            return self[-1]

    def print(self):
        for data in self:
            print(data, end=" -> ")

    def size(self):
        return len(self)


stack = Stack()

stack.push(10)
stack.push(20)
stack.push(30)

print("pop", stack.pop())

stack.print()
print()
print("size", stack.size())
