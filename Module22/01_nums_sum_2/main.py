# TODO здесь писать код
import re

with open('numbers.txt', 'r', encoding='utf-8') as file:
    speakers_file = file.read()
numbers = re.findall(r'\d+', speakers_file)
total_sum = sum(map(int, numbers))
print(total_sum)
