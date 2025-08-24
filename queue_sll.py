# from SL_List import *


# class Queue:
#     def __init__(self):
#         self.list = SLL()
#         self.front = None
#         self.rear = None
#         self.item_count = 0

#     def is_empty(self):
#         return self.list.is_empty()

#     def enqueue(self, data):
#         if self.is_empty():
#             self.list.insert_at_start(data)
#             self.front = data
#             self.rear = data
#             self.item_count += 1
#             return
#         self.list.insert_at_start(data)
#         self.rear = data
#         self.item_count += 1

#     def dequeue(self):
#         if not self.is_empty():
#             if self.item_count == 1:
#                 self.list.delete_at_last()
#                 self.item_count -= 1
#                 self.front = None
#                 self.rear = None
#                 return
#             self.list.delete_at_last()
#             temp = self.list.head
#             while temp.next != None:
#                 temp = temp.next
#             self.front = temp.data
#             self.item_count -= 1

#     def print(self):
#         return self.list.print()

#     def size(self):
#         return self.item_count

#     def get_front(self):
#         return self.front
#     def get_rear(self):
#         return self.rear


# q = Queue()

# q.enqueue(10)
# q.enqueue(20)
# q.enqueue(30)
# q.enqueue(40)
# q.enqueue(50)

# print(q.size())
# q.dequeue()
# q.dequeue()
# q.dequeue()
# q.dequeue()
# # q.dequeue()

# print("get_front",q.get_front())

# q.enqueue(60)
# print(q.size())

# q.dequeue()

# print(q.size())

# q.print()
# print()
# print("this is rear", q.rear)
# print("this is front", q.front)
# print("get_front",q.get_front())
# print("get_rear",q.get_rear())


from SL_List import *


class Queue:
    def __init__(self):
        self.list = SLL()
        self.front = None
        self.rear = None
        self.item_count = 0

    def is_empty(self):
        return self.list.is_empty()

    def enqueue(self, data):
        if self.is_empty():
            self.list.insert_at_start(data)
            self.front = data
            self.rear = data
            self.item_count += 1
            return
        self.list.insert_at_last(data)
        self.rear = data
        self.item_count += 1

    def dequeue(self):
        if not self.is_empty():
            if self.item_count == 1:
                self.list.delete_at_start()
                self.front = None
                self.rear = None
                self.item_count -= 1
                return
            self.list.delete_at_start()
            self.front = self.list.head.data
            self.item_count -= 1

    def print(self):
        return self.list.print()

    def size(self):
        return self.item_count

    def get_front(self):
        return self.front

    def get_rear(self):
        return self.rear


q = Queue()

q.enqueue(10)
# q.enqueue(20)
# q.enqueue(30)
# q.enqueue(40)
# q.enqueue(50)

q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()
q.dequeue()

# print("get_front",q.get_front())

# q.enqueue(60)
# print(q.size())

# q.dequeue()


q.print()
print()
print("size", q.size())
print("get_front", q.get_front())
print("get_rear", q.get_rear())
