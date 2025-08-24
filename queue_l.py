class Queue:
    def __init__(self):
        self.list = []
        self.rear = None
        self.front = None

    def is_empty(self):
        return len(self.list) == 0

    def enqueue(self, data=None):
        self.list.append(data)
        self.rear = self.list[-1]
        if not self.is_empty():
            self.front = self.list[0]


    def dequeque(self):
        if not self.is_empty():
            self.list.pop(0)
            if self.is_empty():
                self.front = None
                self.rear = None 
                return
            self.front = self.list[0]


    def get_front(self):
        return self.front

    def get_rear(self):
        return self.rear

    def size(self):
        return len(self.list)


obj_queue = Queue()

obj_queue.enqueue(10)
obj_queue.enqueue(20)
obj_queue.enqueue(30)
obj_queue.enqueue(40)

obj_queue.dequeque()
# obj_queue.dequeque()


print("front", obj_queue.get_front())
print("rear", obj_queue.get_rear())
print("length", obj_queue.size())
