class Stack(list):

    def is_empty(self):
        return len(self) == 0

    def push(self, data):
        self.append(data)

    def pop(self, index=-1):
        if not self.is_empty():
            return super().pop(index)
        raise IndexError

    def peek(self):
        return self[-1]
    
    def size(self):
        return len(self)

    def insert(self,index,data):
        raise AttributeError


s1 = Stack()
s1.push(10)
s1.push(20)
print(s1.pop())
print(s1.peek())
print(s1.size())

