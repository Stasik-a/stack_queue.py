2from collections import deque

# Стек (LIFO)
stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print("Стек:", stack)
print("Видалений елемент зі стеку:", stack.pop())
print("Стек після видалення:", stack)

print()

# Черга (FIFO)
queue = deque()

queue.append(10)
queue.append(20)
queue.append(30)

print("Черга:", list(queue))
print("Видалений елемент із черги:", queue.popleft())
print("Черга після видалення:", list(queue))
