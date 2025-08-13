# TODO здесь писать код
import os

def count_files_dirs_size(path):
    total_files = 0
    total_dirs = 0
    total_size = 0

    for dirpath, dir_names, filenames in os.walk(path):
        total_files += len(filenames)
        total_dirs += len(dir_names)
        for file in filenames:
            filepath = os.path.join(dirpath, file)
            total_size += os.path.getsize(filepath)

    return total_files, total_dirs, total_size



fail = os.path.abspath(os.path.join('..'))
files, dirs, size = count_files_dirs_size(fail)
print(fail, '\n'
    'Размер каталога (в Кб):  {}\n'
    'Количество подкаталогов:  {}\n'
    'Количество файлов:  {}'.format(size, dirs, files))