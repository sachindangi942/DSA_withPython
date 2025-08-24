class Node:
    def __init__(self, prev=None, data=None, next=None):
        self.prev = prev
        self.data = data
        self.next = next


class DLL:
    def __init__(self, head=None):
        self.head = head

    def is_empty(self):
        return self.head == None

    def insert_at_start(self, data=None):
        new_node = Node(None, data)
        if self.is_empty():
            self.head = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    def insert_at_last(self, data):
        new_node = Node(None, data)
        if self.is_empty():
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        new_node.prev = temp
        temp.next = new_node

    def search(self, data=None):
        if not self.is_empty():
            temp = self.head
            while temp != None:
                if temp.data == data:
                    return temp
                temp = temp.next

    def insert_at_after(self, temp, data=None):
        new_node = Node(None, data, temp.next)
        if not self.is_empty():
            if temp.prev == None:
                new_node.prev = temp
                temp.next = new_node
                return
            elif temp.next == None:
                new_node.prev = temp
                temp.next = new_node
                return
            new_node.prev = temp
            temp.next.prev = new_node
            temp.next = new_node

    def delete_at_start(self):
        if not self.is_empty():
            self.head.next.prev = None
            self.head = self.head.next
            return

    def delete_at_last(self):
        if not self.is_empty():
            if self.head.next == None:
                self.head = None
                return
            temp = self.head
            while temp.next != None:
                temp = temp.next
            temp.prev.next = None

    def delet_item(self, data=None):
        if not self.is_empty():
            temp = self.head
            while temp != None:
                if temp.data == data:
                    if temp.prev == None:
                        self.delete_at_start()
                        return
                    elif temp.next == None:
                        self.delete_at_last()
                        return
                    temp.prev.next = temp.next
                    temp.next.prev = temp.prev
                temp = temp.next

    def __iter__(self):
        self.current = self.head
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        data = self.current.data
        self.current = self.current.next
        return data


myList = DLL()
myList.insert_at_start(10)
myList.insert_at_start(9)
myList.insert_at_start(8)
myList.insert_at_last(11)
myList.insert_at_after(myList.search(11), 12)
myList.insert_at_after(myList.search(10), 100)

# myList.delete_at_start()
# myList.delete_at_last()
myList.delet_item(10)
# myList.search(12)


for data in myList:
    print(data, end=" -> ")
