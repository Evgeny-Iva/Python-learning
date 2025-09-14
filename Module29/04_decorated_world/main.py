# TODO здесь писать код
from collections.abc import Callable
import functools


def decorated_decorator(*decorated_args, **decorated_kwargs) -> Callable:
    """Декоратор. Принимает другие декораторы"""
    def actual_decorate(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapped(*args, **kwargs):
            print('Аргументы декоратора:', decorated_args, decorated_kwargs)
            result = func(*args, **kwargs)
            return result
        return wrapped
    return actual_decorate


@decorated_decorator(100, 'рублей', 200, 'друзей')
def decorated_function(text: str, num: int) -> None:
    print("Привет", text, num)


decorated_function("Юзер", 101)