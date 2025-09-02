# TODO здесь писать код
import os

def gen_files_path(target_dir, start_path='C:\\'):
    for dirpath, dirnames, filenames in os.walk(start_path):
        if target_dir in dirnames:
            target_path = os.path.join(dirpath, target_dir)
            for cur_path, _, files in os.walk(target_path):
                yield os.path.join(cur_path)
            print()
            break


name =  input('Введите название файла ')
files = list(gen_files_path(name))
print(f'Найден путь к файлу: {files}')
