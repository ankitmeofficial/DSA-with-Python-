stack=[]

# push , pop ,peek , is empty 
stack.append('A') 
stack.append('B') 
stack.append('C')
stack.append('D')

print(stack)

stack.pop()
print(stack)

print(stack[-1])

# is empty 
isempty1= bool(stack)
print(isempty1)

isempty = not bool(stack)
print(isempty)






