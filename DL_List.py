class Node:
    def __init__(self, prev=None, data=None, next=None):
        self.prev = prev
        self.data = data
        self.next = next


class DL_List:
    def __init__(self, start=None):
        self.start = start

    def is_empty(self):
        return self.start == None

    def insert_at_first(self, data):
        new_node = Node(None, data, self.start)
        if self.start is not None:
            self.start.prev = new_node
        self.start = new_node

    def insert_at_last(self, data):
        new_node = Node(None, data)
        if self.start == None:
            self.start = new_node
            return
        temp = self.start
        while temp.next != None:
            temp = temp.next
        temp.next = new_node
        new_node.prev = temp

    def search(self, data):
        if self.is_empty():
            print("empty")
            return None
        temp = self.start
        while temp:
            if temp.data == data:
                return temp
            temp = temp.next

    def insert_after(self, temp, data):
        if temp is None:
            return
        new_node = Node()
        new_node.data = data
        new_node.next = temp.next
        new_node.prev = temp
        if temp.next is not None:
            temp.next.prev = new_node
        temp.next = new_node

    def print(self):
        if self.is_empty():
            print("list empty")
        else:
            temp = self.start
            while temp is not None:
                print(temp.data, end=" -> ")
                temp = temp.next

    def delete_first(self):
        if self.start != None:
            if self.start.next == None:
                self.start = None
                return
            self.start.next.prev = None
            self.start = self.start.next

    def delete_last(self):
        if self.start != None:
            if self.start.next == None:
                self.start = None
            else:
                temp = self.start
                while temp.next != None:
                    temp = temp.next
                temp.prev.next = None

    def delete_node(self, data):
        if self.start != None:
            temp = self.start
            while temp:
                if temp.data == data:
                    if temp.next != None:
                        temp.next.prev = temp.prev
                    if temp.prev != None:
                        temp.prev.next = temp.next
                    else:
                        self.start = temp.next

                temp = temp.next

    def __iter__(self):
        return DL_Iter(self.start)


class DL_Iter:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current == None:
            raise StopIteration
        data = self.current.data
        self.current = self.current.next
        return data


# mylist = DL_List()

# mylist.insert_at_first(12)
# mylist.insert_at_first(11)
# mylist.insert_at_last(13)
# mylist.insert_after(mylist.search(13), 14)
# mylist.insert_after(mylist.search(14), 15)
# mylist.delete_first()
# mylist.delete_last()
# mylist.delete_node(12)
# # mylist.print()
# for x in mylist:
#     print(x)
