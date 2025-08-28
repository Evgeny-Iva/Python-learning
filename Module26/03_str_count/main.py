# TODO здесь писать код
import os

def search(parent_directory):
    lis_dir = os.listdir(parent_directory)
    print(lis_dir)
    for name in lis_dir:
        path = os.path.join(parent_directory, name)
        flag = os.path.isfile(path)
        if flag:
            if path.endswith('.py'):
                counting_lines(path)
        else:
            search(path)

def counting_lines(path):
    count = 0
    with open(path, 'r', encoding='utf-8') as file:
        for line in file:
            if line != ' ':
                count += 1
        print(path, count)



current_directory = os.getcwd()
print("Текущая директория:", current_directory)
parent_directory = os.path.dirname(current_directory)
print("Родительская директория:", parent_directory)

search(parent_directory)