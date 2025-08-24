from SL_List import *

class Stack(SLL):
    def push(self,data):
        self.insert_at_start(data)
    
    def pop(self):
        if not self.is_empty():
            self.delete_at_start()
    
    def peek(self):
        if not self.is_empty():
            return self.head.data
    
    def print(self):
        return super().print()
    

stk = Stack()

stk.push(10)
stk.push(20)
stk.push(30)
stk.push(40)
stk.push(50)
 
stk.print()

stk.pop()
print()
stk.print()
print()
print(stk.peek())