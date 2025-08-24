class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class CLL:
    def __init__(self, last=None):
        self.last = last

    def is_empty(self):
        return self.last == None

    def insert_at_start(self, data=None):
        new_node = Node(data)
        if self.is_empty():
            new_node.next = new_node
            self.last = new_node
            return
        new_node.next = self.last.next
        self.last.next = new_node

    def insert_at_last(self, data=None):
        new_node = Node(data)
        if self.is_empty():
            new_node.next = new_node
            self.last = new_node
            return
        new_node.next = self.last.next
        self.last.next = new_node
        self.last = new_node

    def search(self, data=None):
        if not self.is_empty():
            if self.last.data == data:
                return self.last
            temp = self.last.next
            while True:
                if temp.data == data:
                    return temp
                temp = temp.next
                if self.last.next == temp:
                    break
        else:
            print("List is empty")

    def insert_at_after(self,temp,data=None):
        new_node = Node(data,temp.next)
        temp.next = new_node
        if temp == self.last:
            self.last = new_node
        
    def delete_at_start(self):
        if not self.is_empty():
            if self.last == self.last.next:
                self.last = None
                return
            self.last.next = self.last.next.next

    def delete_at_last(self):
        if not self.is_empty():
            if self.last == self.last.next:
                self.last =None
                return
            temp = self.last.next
            while temp.next != self.last:
                temp = temp.next
            temp.next = self.last.next
    # _______________________________________

    def __iter__(self):
        self.current = self.last
        self.start = self.last
        self.started = False
        return self

    def __next__(self):
        if self.current == None:
            raise StopIteration
        if self.current == self.start and self.started:
            raise StopIteration
        self.started = True
        data = self.current.next.data
        self.current = self.current.next
        return data


# _________________________________________

myList = CLL()

myList.insert_at_start(12)
myList.insert_at_start(11)
myList.insert_at_start(10)

myList.insert_at_last(13)
myList.insert_at_last(14)
myList.insert_at_after(myList.search(12),100)

myList.delete_at_start()
myList.delete_at_last()

for data in myList:
    print(data, end=" -> ")
