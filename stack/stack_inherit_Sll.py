import sys,os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from SL_List import *

class Stack(SLL):

    def is_empty(self):
        return super().is_empty()
    
    def push(self,data):
        self.insert_at_start(data)

    def pop(self):
        if not self.is_empty():
            data = self.head.data
            self.delete_at_start()
            return data
        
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

print("pop",stk.pop())

print("peek",stk.peek())

stk.print()