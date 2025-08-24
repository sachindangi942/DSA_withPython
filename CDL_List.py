class Node:
    def __init__(self, prev=None, data=None, next=None):
        self.prev = prev
        self.data = data
        self.next = next


class DCLL:
    def __init__(self, start=None):
        self.start = start

    def is_empty(self):
        return self.start == None

    def insert_at_start(self, data=None):
        new_node = Node(None, data)
        if self.is_empty():
            new_node.next = new_node
            new_node.prev = new_node
            self.start = new_node
            return
        new_node.next = self.start
        new_node.prev = self.start.prev
        self.start.prev.next = new_node
        self.start.prev = new_node
        self.start = new_node

    def insert_at_last(self, data=None):
        new_node = Node(None, data)
        if self.is_empty():
            new_node.next = new_node
            new_node.prev = new_node
            self.start = new_node
            return
        new_node.next = self.start
        new_node.prev = self.start.prev
        self.start.prev.next = new_node
        self.start.prev = new_node

    def search(self, data=None):
        if not self.is_empty():
            temp = self.start
            while True:
                if temp.data == data:
                    return temp
                temp = temp.next
                if temp == self.start:
                    break

    def insert_after(self, temp, data=None):
        new_node = Node(None, data)
        new_node.next = temp.next
        new_node.prev = temp
        temp.next.prev = new_node
        temp.next = new_node

    def print(self):
        if not self.is_empty():
            temp = self.start
            while True:
                print(temp.data, end=" -> ")
                temp = temp.next
                if temp == self.start:
                    break

    def delete_at_start(self):
        if not self.is_empty():
            if self.start == self.start.next:
                self.start = None
                return
            self.start.next.prev = self.start.prev
            self.start.prev.next = self.start.next
            self.start = self.start.next

    def delete_at_last(self):
        if not self.is_empty():
            if self.start == self.start.next:
                self.start = None
                return
            self.start.prev.prev.next = self.start
            self.start.prev = self.start.prev.prev

    def delete_item(self, data=None):
        if not self.is_empty():
            if self.start == self.start.next:
                if self.start.data == data:
                    self.start = None
                    return
            else:
                temp = self.start
                while True:
                    if temp.data == data:
                        if temp == self.start:
                            self.delete_at_start()
                            return
                        elif temp == self.start.prev:
                            self.delete_at_last()
                            return
                        else:
                            temp.next.prev = temp.prev
                            temp.prev.next = temp.next
                        return
                    temp = temp.next
                    if temp == self.start:
                        break


myList = DCLL()
myList.insert_at_start(12)
myList.insert_at_start(11)
myList.insert_at_last(13)
myList.insert_after(myList.search(13), 14)
# myList.delete_at_start()
# myList.delete_at_last()
myList.delete_item(11)

myList.print()
