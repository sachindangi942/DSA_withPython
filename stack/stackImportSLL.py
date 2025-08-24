import sys,os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from SL_List import *

class Stack:
    def __init__(self):
        self.list = SLL()
    def is_empty(self):
        return self.list.is_empty()
    
    def push(self,data):
        self.list.insert_at_start(data)

    def pop(self):
        if not self.is_empty():
            data = self.list.head.data
            self.list.delete_at_start()
            return data
    def peek(self):
        if not self.is_empty():
            return self.list.head.data
        
    def Print(self):
        temp = self.list.head
        while temp is not None:
            print(temp.data,end=" -> ")
            temp = temp.next

stk = Stack()

stk.push(10)
stk.push(20)
stk.push(30)

print("pop",stk.pop())
print()

print("peek",stk.peek())
stk.Print()