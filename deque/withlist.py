queue=[]
# enqueue dequeue peek and empty 
# enqueue
queue.append('A')
queue.append('B')
queue.append('C')
queue.append('D')

print(queue)

# dequeue
queue.pop(0)
print(queue)

# peek
print(queue[0])

# isempty 
isempty=bool(queue)
print(isempty)


queue.pop(0)
queue.pop(0)
queue.pop(0)
print(queue)
print(isempty)







