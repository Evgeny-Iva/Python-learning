# TODO здесь писать код
from functools import wraps
from typing import Callable

route = {}

def callback(path: str):
    def decorator(func: Callable) -> Callable:
        route[path] = func
        return func
    return decorator




@callback('//')
def example() -> str:
    print('Пример функции, которая возвращает ответ сервера')
    return 'OK'


path = '//'

if path in route:
    response = route[path]()
    print('Ответ:', response)
else:
    print('Такого пути нет')