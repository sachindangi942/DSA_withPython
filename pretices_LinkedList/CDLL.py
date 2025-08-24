class Node:
    def __init__(self, prev=None, data=None, next=None):
        self.prev = prev
        self.data = data
        self.next = next


class CDLL:
    def __init__(self, head=None):
        self.head = head

    def is_empty(self):
        return self.head == None

    def insert_at_start(self, data=None):
        new_node = Node(None, data)
        if self.is_empty():
            new_node.next = new_node
            new_node.prev = new_node
            self.head = new_node
            return
        new_node.next = self.head
        new_node.prev = self.head.prev
        self.head.prev.next = new_node
        self.head.prev = new_node
        self.head = new_node

    def insert_at_last(self, data=None):
        new_node = Node(None, data)
        if self.is_empty():
            new_node.next = new_node
            new_node.prev = new_node
            self.head = new_node
            return
        new_node.next = self.head
        new_node.prev = self.head.prev
        self.head.prev.next = new_node
        self.head.prev = new_node

    def search(self, data=None):
        if not self.is_empty():
            temp = self.head
            while True:
                if temp.data == data:
                    return temp
                temp = temp.next
                if temp == self.head:
                    break

    def insert_at_after(self, temp, data=None):
        new_node = Node(temp, data, temp.next)
        if not self.is_empty():
            temp.next = new_node
            temp.next.prev = new_node
            return

    def delete_at_start(self):
        if not self.is_empty():
            if self.head == self.head.next:
                self.head = None
                return
            self.head.prev.next = self.head.next
            self.head.next.prev = self.head.prev
            self.head = self.head.next

    def delete_at_last(self):
        if not self.is_empty():
            if self.head == self.head.next:
                self.head = None
                return
            self.head.prev.prev.next = self.head
            self.head.prev = self.head.prev.prev

    def delete_item(self, data=None):
        if self.is_empty():
            return
        elif self.head.data == data:
            self.delete_at_start()
            return
        elif self.head.prev.data == data:
            self.delete_at_last()
            return
        else:
            temp = self.head
            while True:
                if temp.data == data:
                    temp.prev.next = temp.next
                    temp.next.prev = temp.prev
                    return
                temp = temp.next
                if temp == self.head:
                    break

    # _____________________________________________

    def __iter__(self):
        self.current = self.head
        self.start = self.head
        self.started = False
        return self

    def __next__(self):
        if self.head == None:
            raise StopIteration
        if self.current == self.head and self.started:
            raise StopIteration
        self.started = True
        data = self.current.data
        self.current = self.current.next
        return data


# ______________________________________________________

myList = CDLL()

myList.insert_at_start(10)
myList.insert_at_start(9)
myList.insert_at_start(8)

myList.insert_at_last(11)
myList.insert_at_last(12)

myList.insert_at_after(myList.search(12), 13)
myList.insert_at_after(myList.search(10), 100)
myList.insert_at_after(myList.search(8), 80)

myList.delete_at_start()

myList.delete_at_last()

myList.delete_item(12)


for data in myList:
    print(data, end=" -> ")
