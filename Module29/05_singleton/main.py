# TODO здесь писать код
import functools
from collections.abc import Callable

def singleton(cls):
    @functools.wraps(cls)
    def wrapped(*args, **kwargs):
        result = cls
        return result
    return wrapped

@singleton
class Example:
    pass


my_obj = Example()
my_another_obj = Example()

print(id(my_obj))
print(id(my_another_obj))

print(my_obj is my_another_obj)