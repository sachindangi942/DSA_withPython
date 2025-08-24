class Deque:
    def __init__(self):
        self.list = []

    def is_empty(self):
        return len(self.list)==0
    
    def insert_front(self,data):
        self.list.insert(0,data)

    def insert_rear(self,data):
        self.list.append(data)

    def delete_front(self):
        if not self.is_empty():
            del self.list[0]
    
    def delete_rear(self):
        if not self.is_empty():
            del self.list[-1]

    def get_front(self):
        if not self.is_empty():
            return self.list[0]
    
    def get_rear(self):
        if not self.is_empty():
            return self.list[-1]
    
    def size(self):
        return len(self.list)

q1 = Deque()

q1.insert_front(10)
q1.insert_front(20)

q1.insert_rear(30)
q1.insert_rear(40)

q1.delete_front()

q1.delete_rear()

print()
print("front",q1.get_front())
print()
print("rear ",q1.get_rear())
print()
print(q1.size())