# class Node:
#     def __init__(self, data, next=None):
#         self.data = data
#         self.next = next


# class singliLinked:
#     def __init__(self):
#         self.Head = None

#     def insert_at_first(self, data):
#         new_Node = Node(data, self.Head)
#         self.Head = new_Node

#     def insert(self, data):
#         newNode = Node(data)
#         if self.Head is None:
#             self.Head = newNode
#         else:
#             temp = self.Head
#             while temp.next:
#                 temp = temp.next
#             temp.next = newNode

#     def Disply(self):
#         temp = self.Head
#         while temp:
#             print(temp.data, end=" -> ")
#             temp = temp.next
#         print("None")

#     def search(self, data):
#         temp = self.Head
#         if temp is None:
#             return None
#         else:
#             while temp is not None:
#                 if temp.data == data:
#                     return temp
#                 temp = temp.next


# li = singliLinked()
# li.insert(120)
# li.insert(55)
# li.insert(657)
# li.insert_at_first(500)
# print(li.search(55))


# li.Disply()


class Node:
    def __init__(self, data=None, next=None):
        self.data = data
        self.next = next


class LinkedList:
    def __init__(self, data=None):
        self.head = data

    def insert_at_first(self, data):
        new_Node = Node(data, self.head)
        self.head = new_Node

    def insert_at_last(self, data):
        new_Node = Node(data)
        if self.head is None:
            self.head = new_Node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_Node
    # def insert_at_after(self,temp,data=None):
    #     if self.head is None:
    #         return None
    #     elif self.head.next is None:
    #         self.head = None
    #     else:
    #         while self.head.next:
    #             self.head.data = temp
    #             self.head = self.head.next

    #         return None

    def search(self, data):
        temp = self.head
        while temp is not None:
            if temp.data == data:
                print(temp.data)
                return temp
            temp = temp.next
        return None

    def Display(self):
        temp = self.head
        if temp is None:
            print("List is empty")
            return None
        else:
            while temp:
                print(temp.data, end=" -> ")
                temp = temp.next
            return None
    def insert_after(self,temp,data):
        if temp is not None:
            new_Node = Node(data,temp.next)
            temp.next = new_Node

li = LinkedList()
li.insert_at_first(20)
li.insert_at_first(25)
li.insert_at_last(30)
li.search(30)
li.insert_at_after(30)
li.Display()
