# TODO здесь писать код
class Stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def my_pop(self):
        if not self.is_empty():
            return self.items.pop()

    def peek(self):
        if not self.is_empty():
            return self.items[-1]
        else:
            print('Стек пуст')
            return None

    def is_empty(self):
        return len(self.items) == 0


class TaskManager:
    def tacks(self):
        my_tacks = input('Напишите задачу ')
        priority = input(int('выставите приоритет '))



stack = Stack()

stack.push(5)
stack.push(10)

print(stack.peek())
print(stack.my_pop())
print(stack.my_pop())