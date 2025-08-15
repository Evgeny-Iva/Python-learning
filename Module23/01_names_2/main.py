# TODO здесь писать код
def name_verification():
    sym_sum = 0
    with open('people.txt', encoding='utf-8') as file:
        for line in file:
            try:
                length = len(line)
                if line.endswith('\n'):
                    length -= 1
                if length < 3:
                    raise ValueError("Слишком короткая строка")
                sym_sum += length
            except ValueError:
                continue

    print(sym_sum)