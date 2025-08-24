class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class CLL:
    def __init__(self, last=None):
        self.last = last

    def is_empty(self):
        return self.last == None

    def insert_at_first(self, data):
        new_node = Node(data)
        if self.is_empty():
            new_node.next = new_node
            self.last = new_node
        elif self.last.next == None:
            new_node.next = self.last
            self.last.next = new_node
        else:
            new_node.next = self.last.next
            self.last.next = new_node

    def print(self):
        if self.is_empty():
            print("list is empty")
            return
        temp = self.last.next
        while True:
            print(temp.data, end=" => ")
            temp = temp.next
            if temp == self.last.next:
                break

    def insert_at_last(self, data):
        new_node = Node(data)
        if self.is_empty():
            new_node.next = new_node
            self.last = new_node
            return
        new_node.next = self.last.next
        self.last.next = new_node
        self.last = new_node

    def search(self, data=None):
        if data == None:
            return
        if self.is_empty():
            print("list is empty")
            return
        temp = self.last.next
        while temp:
            if temp.data == data:
                return temp
            temp = temp.next
            if temp == self.last.next:
                break

    def insert_after(self, temp, data):
        if temp == None:
            return
        new_node = Node(data, temp.next)
        temp.next = new_node
        if temp == self.last:
            self.last = new_node

    def delete_first(self):
        if self.is_empty():
            return
        if self.last == self.last.next:
            self.last = None
            return
        self.last.next = self.last.next.next

    def delete_last(self):
        if not self.is_empty():
            if self.last == self.last.next:
                self.last = None
                return
            temp = self.last.next
            while temp.next != self.last:
                temp = temp.next
            temp.next = self.last.next
            self.last = temp

    def delete_item(self, data=None):
        if not self.is_empty():
            if self.last == self.last.next:
                if self.last.data == data:
                    self.last = None
                    return
            if self.last.next.data == data:
                self.delete_first()
                return
            if self.last.data == data:
                self.delete_last()
                return
            temp = self.last.next
            while temp.next != self.last:
                if temp.next.data == data:
                    temp.next = temp.next.next
                    break
                temp = temp.next

    def __iter__(self):
        if self.last is None:
            return None
        return CLL_iteretor(self.last.next)


class CLL_iteretor:
    def __init__(self, start):
        self.current = start
        self.start = start
        self.stared = False

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration
        if self.current == self.start and self.stared:
            raise StopIteration
        self.stared = True
        data = self.current.data
        self.current = self.current.next
        return data


myList = CLL()
myList.insert_at_first(12)
myList.insert_at_first(11)
myList.insert_at_first(10)
myList.insert_at_last(13)
# myList.search()
# myList.insert_after(myList.search(13), 14)
# myList.delete_first()
# myList.delete_last()
# myList.delete_item(12)
# myList.print()
for x in myList:
    print(x)
