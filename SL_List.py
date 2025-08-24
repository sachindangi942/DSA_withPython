# class Node:
#     def __init__(self, data=None, next=None):
#         self.data = data
#         self.next = next


# class Linked_List:
#     def __init__(self, start=None):
#         self.start = start

#     def is_Empty(self):
#         return self.start == None

#     def insert_at_start(self, data):
#         new_Node = Node(data, self.start)
#         self.start = new_Node

#     def insert_at_last(self, data):
#         new_Node = Node(data)
#         if not self.is_Empty():
#             temp = self.start
#             while temp.next:
#                 temp = temp.next
#             temp.next = new_Node
#         else:
#             self.start = new_Node

#     def search(self, data):
#         temp = self.start
#         while temp:
#             if temp.data == data:
#                 return temp
#             temp = temp.next

#     def insert_at_after(self, temp, data):
#         if temp is not None:
#             new_Node = Node(data, temp.next)
#             temp.next = new_Node

#     def print(self):
#         temp = self.start
#         while temp:
#             print(temp.data, end=" -> ")
#             temp = temp.next

#     def delete_fist(self):
#         temp = self.start
#         self.start = temp.next

#     def delete_last(self):
#         if self.start is None:
#             pass
#         elif self.start.next is None:
#             self.start = None
#         else:
#             temp = self.start
#             while temp.next.next is not None:
#                 temp = temp.next
#             temp.next = None

#     def delete_Item(self, data):
#         if self.start is None:
#             pass
#         elif self.start.next == None:
#             if self.start.data == data:
#                 self.start = None
#         else:
#             temp = self.start
#             if temp.data == data:
#                 self.start = temp.next
#             else:
#                 while temp.next is not None:
#                     if temp.next.data == data:
#                         temp.next = temp.next.next
#                         break
#                     temp = temp.next


# myList = Linked_List()
# myList.is_Empty()
# myList.insert_at_start(10)
# myList.insert_at_last(15)
# myList.insert_at_last(20)
# myList.insert_at_after(myList.search(20), 25)
# myList.insert_at_after(myList.search(15),16)
# # myList.delete_fist()
# # myList.delete_last()
# myList.delete_Item(30)
# myList.print()


class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class SLL:
    def __init__(self, head=None):
        self.head = head

    def is_empty(self):
        return self.head == None

    def insert_at_start(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            return
        new_node.next = self.head
        self.head = new_node

    def insert_at_last(self, data):
        new_node = Node(data)
        if self.is_empty():
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def search(self, data=None):
        if not self.is_empty():
            temp = self.head
            while temp:
                if temp.data == data:
                    return temp
                temp = temp.next
            return None

    def insert_at_after(self, temp, data=None):
        new_node = Node(data, temp.next)
        temp.next = new_node

    def delete_at_start(self):
        if not self.is_empty():
            self.head = self.head.next
            return

    def delete_at_last(self):
        if not self.is_empty():
            if self.head.next == None:
                self.head = None
                return
            temp = self.head
            while temp.next.next:
                temp = temp.next
            temp.next = None

    def print(self):
        if not self.is_empty():
            temp = self.head
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
        return None

    def delete_item(self, data=None):
        if data == None:
            return
        if not self.is_empty():
            if self.head.next == None:
                if self.head.data == data:
                    self.head = None
                    return
            elif self.head.data == data:
                self.delete_at_start()
            else:
                temp = self.head
                while temp:
                    if temp.next.data == data:
                        temp.next = temp.next.next
                        return
                    temp = temp.next

    def __iter__(self):
        self.current = self.head
        return self

    def __next__(self):
        if self.current == None:
            raise StopIteration
        data = self.current.data
        self.current = self.current.next
        return data


mylist = SLL()


# mylist.insert_at_start(12)
# mylist.insert_at_start(11)
# mylist.insert_at_last(13)
# mylist.insert_at_last(14)
# mylist.insert_at_start(10)
# mylist.insert_at_after(mylist.search(14), 15)
# # mylist.delete_at_start()
# # mylist.delete_at_last()
# # mylist.delete_item(10)
# # mylist.print()
# for obj in mylist:
#     print(obj,end=" -> ")