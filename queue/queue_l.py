class Queue:
    def __init__(self):
        self.list = []
        self.front = None
        self.back = None
        self.item_count = 0 

    def is_empty(self):
        return len(self.list) == 0 
    
    def enqueue(self,data):
        self.list.append(data)
        self.back = self.list[-1]
        self.item_count +=1
        if self.item_count == 1:
            self.front = self.list[0]
        
    def dequeue(self):
        if not self.is_empty():
            self.list.pop()
            self.item_count -=1
            self.front = self.list[0]
            

