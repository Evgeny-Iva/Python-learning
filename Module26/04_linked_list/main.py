# TODO здесь писать код
from types import new_class


class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def __str__(self):
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        return " -> ".join(elements)

    def append(self, date):
        new_node = Node(date)
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def get(self, index):
        if index < 0:
            raise IndexError('Индекс не может быть ниже нуля')

        current = self.head
        current_index = 0
        while current is not None:
            if current_index == index:
                return current.data
            current = current.next
            current_index += 1

        raise IndexError('Индекс в не диапазона')

    def remove(self, index):
        if index < 0:
            raise IndexError('Индекс не может быть ниже нуля')

        if self.head is None:
            raise IndexError('Список пуст')

        if index == 0:
            self.head = self.head.next
            return

        current = self.head
        current_index = 0
        while current is not None and current_index < index - 1:
            current = current.next
            current_index += 1

        if current is None or current.next is None:
            raise IndexError('Индекс вне диапазона')

        current.next = current.next.next


my_list = LinkedList()
my_list.append(10)
my_list.append(20)
my_list.append(30)
print('Текущий список:', my_list)
print('Получение третьего элемента:', my_list.get(2))
print('Удаление второго элемента.')
my_list.remove(1)
print('Новый список:', my_list)