class PriorityQueue:
    def __init__(self):
        self.list = []

    def push(self, priority, data):
        index = 0
        while index < len(self.list) and self.list[index][0]<priority:
            index += 1
        self.list.insert(index, (priority, data))

    def is_empty(self):
        return len(self.list) == 0

    def pop(self):
        if not self.is_empty():
            return self.list.pop(0)[1]


    def size(self):
        return len(self.list)


pq = PriorityQueue()

pq.push(7,10)
pq.push(2,250)
pq.push(4,400)
pq.push(1,100)

print("pop",pq.pop())

print(pq.list)


print(pq.is_empty())