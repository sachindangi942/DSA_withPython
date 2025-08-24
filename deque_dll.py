class Node:
    def __init__(self, prev=None, data=None, next=None):
        self.prev = prev
        self.data = data
        self.next = next


class Deque:
    def __init__(self):
        self.front = None
        self.rear = None
        self.item_count = 0

    def is_empty(self):
        return self.item_count == 0

    def insert_front(self, data):
        new_node = Node(None, data)
        if not self.is_empty():
            new_node.next = self.front
            self.front.prev = new_node
            self.front = new_node
            self.item_count += 1
            return
        self.front = self.rear = new_node
        self.item_count += 1

    def insert_rear(self, data):
        new_node = Node(None, data)
        if not self.is_empty():
            new_node.prev = self.rear
            self.rear.next = new_node
            self.rear = new_node
            self.item_count += 1
            return
        self.front = self.rear = new_node
        self.item_count += 1

    def delete_front(self):
        if not self.is_empty():
            if self.front == self.rear:
                self.rear = self.front = None
                self.item_count -=1
                return
            self.front = self.front.next
            self.front.prev = None
            self.item_count -= 1

    def delete_rear(self):
        if not self.is_empty():
            if self.front == self.rear:
                self.rear = self.front = None
                self.item_count -= 1 
                return
            self.rear = self.rear.prev
            self.rear.next = None
            self.item_count -=1

    def get_front(self):
        return self.front.data if self.front else None

    def get_rear(self):
        return self.rear.data if self.rear else None
        
    def size(self):
        return self.item_count


q1 = Deque()

q1.insert_front(20)
q1.insert_front(10)

q1.insert_rear(30)
q1.insert_rear(40)

# q1.delete_front()
# q1.delete_front()

q1.delete_rear()
q1.delete_rear()
q1.delete_rear()
q1.delete_rear()

print("front", q1.get_front())
print("rear", q1.get_rear())
print("size",q1.size())
