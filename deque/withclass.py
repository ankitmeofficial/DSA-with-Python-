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

    def isEmpty(self):
        return len(self.queue)==0
    
    def size(self):
        return len(self.queue)

myqueue=queue()
myqueue.enqueue('A')
myqueue.enqueue('B')
myqueue.enqueue('C')
myqueue.enqueue('D')

print('myqueue',myqueue.queue)
myqueue.dequeue()

print('after queue',myqueue.queue)
print(myqueue.peek())
print(myqueue.isEmpty())
print(myqueue.size())





