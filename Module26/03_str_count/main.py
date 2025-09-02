# TODO здесь писать код
import os

def search(parent_directory):
    lis_dir = os.listdir(parent_directory)
    for name in lis_dir:
        path = os.path.join(parent_directory, name)
        flag = os.path.isfile(path)
        if flag:
            if path.endswith('.py'):
                count = counting_lines(path)
                yield f'Название и количество: {name} - {count}'
        else:
            yield from search(path)

def counting_lines(path):
    count = 0
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            if line != ' ' and '#' not in line:
                count += 1
        return count

def my_print(text):
    for line in text:
        print(line)


current_directory = os.getcwd()
print("Текущая директория:", current_directory)
parent_directory = os.path.dirname(current_directory)
print("Родительская директория:", parent_directory)

text = search(parent_directory)
my_print(text)