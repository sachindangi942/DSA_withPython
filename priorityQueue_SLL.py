class Node:
    def __init__(self, data=None, priority=None, next=None):
        self.data = data
        self.priority = priority
        self.next = next


class PriorityQueue:
    def __init__(self):
        self.start = None

    def push(self, data, priority):
        new_node = Node(data, priority)
        if self.start is None or self.start.priority > priority:
            new_node.next = self.start
            self.start = new_node
            return
        temp = self.start
        while temp.next and temp.next.priority <= priority:
            temp = temp.next 
        new_node.next = temp.next
        temp.next = new_node

    def pop(self):
        if not self.start is None:
            data = self.start.data
            self.start = self.start.next
            return data






    def print(self):
        temp = self.start
        while temp:
            print(f"[{temp.data}, p ={temp.priority}]",end=' ')
            temp = temp.next


p = PriorityQueue()

p.push(50, 5)
p.push(30, 3)
p.push(20,2)
p.push(40,4)
p.push(60,6)


print("pop",p.pop())

p.print()
