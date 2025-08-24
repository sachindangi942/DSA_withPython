class Stack:
    def __init__(self):
        self.item = []

    def is_empty(self):
        return len(self.item) == 0

    def push(self, data):
        self.item.append(data)

    def pop(self):
        if not self.is_empty():
            return self.item.pop()
        raise IndexError("List is empty")

    def peek(self):
        if not self.is_empty():
            return self.item[-1]
        raise IndexError("List is empty")

    def size(self):
        return len(self.item)


myStack = Stack()

# myStack.push(10)
# myStack.push(20)
# myStack.push(30)
# myStack.push(40)
# print(myStack.peek())
# print(myStack.pop())
# print(myStack.peek())
