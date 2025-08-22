# TODO здесь писать код
class MyDict(dict):
    def get(self, key, default=0):
        return super().get(key, default)


my_dict = MyDict({'a': 1, 'b': 2})

assert my_dict.get('a') == 1
assert my_dict.get('c') == 0
assert my_dict.get('c', 5) == 5

print('Успешно')
