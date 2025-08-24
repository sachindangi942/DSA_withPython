class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next
class Singly_linkedList:
    def __init__(self, data=None):
        self.start = data
    def isEmpty(self):
        return self.start == None
    def insert_at_first(self, data):
        new_Node = Node(data, self.start)
        self.start = new_Node
    def insert_at_last(self, data):
        new_Node = Node(data)
        if self.isEmpty():
            self.start = new_Node
        else:
            temp = self.start
            while temp.next is not None:
                temp = temp.next
            temp.next = new_Node
    def search(self, data):
        temp = self.start
        while temp is not None:
            if temp.data == data:
                print(temp.data)
                return temp
            temp = temp.next
    def insert_after(self, temp, data):
        new_Node = Node(data, temp.next)
        temp.next = new_Node
    def delete_first(self):
        if self.start is not None:
            self.start = self.start.next
    def delete_last(self):
        if self.start is None:
            pass
        elif self.start.next is None:
            self.start = None
        else:
            temp = self.start
            while temp.next.next is not None:
                temp = temp.next
            temp.next = None
    def print(self):
        if self.isEmpty():
            print("Empty list")
        else:
            temp = self.start
            while temp is not None:
                print(temp.data, end="-> ")
                temp = temp.next
    def delete_Item(self, data):
        if self.start is None:
            pass
        elif self.start.next is None:
            if self.start.data == data:
                self.start = None
        else:
            temp = self.start
            while temp.next is not None:
                if temp.next.data == data:
                    temp.next = temp.next.next
                    break
                temp = temp.next
        # def __iter__(self):
        #     self.current = self.start
        #     return self
        # def __next__(self):
        #     if self.current is None:
        #         raise StopIteration
        #     else:
        #         data = self.current.data
        #         self.current = self.current.next
        #         return data

    def __iter__(self):
            return iterator(self.start)
        
class iterator:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self
    def __next__(self):
        if self.current is None:
            raise StopIteration
        data = self.current.data 
        self.current = self.current.next
        return data




myList = Singly_linkedList()
# myList.insert_at_first(10)
myList.insert_at_last(15)
# myList.search(10)
myList.insert_after(myList.search(15), 25)
myList.insert_after(myList.search(15), 20)
# myList.delete_first()
# myList.delete_last()
myList.delete_Item(20)
myList.print()

for c in myList:
    print(c)
