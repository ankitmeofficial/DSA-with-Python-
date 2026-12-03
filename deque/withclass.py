class queue :
    def __init__(self):
        self.queue=[]

    def enqueue(self, element):
        self.queue.append(element)
    def dequeue(self):
        if self.isEmpty():
            return "queue is empty"
        self.queue.pop(0)
    def peek(self):
        if self.isEmpty():
            return "queue is empty"
        return self.queue[0]

    def isempty(self):
        return len(self.queue)==0
    
    def size(self):
        return len(self.queue)




