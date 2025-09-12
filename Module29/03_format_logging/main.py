# TODO здесь писать код
import functools
from collections.abc import Callable
from datetime import datetime, timezone
import time


def log_methods(date_format):
    """Декоратор. Выводит дату и время запуска класса"""
    def decorate(cls):
        original_init = cls.__init__

        @functools.wraps(cls)
        def new_init(*args, **kwargs):
            cls_name = args[0].__class__.__name__ if args else 'UnknownClass'
            method_name = cls.__name__
            current_time = datetime.now(timezone.utc).strftime(date_format)
            print(f"- Запускается '{cls_name}.test_sum_1'. Дата и время запуска: {current_time}")
            original_init(*args, **kwargs)

        cls.__init__ = new_init
        return cls
    return decorate

def timer(func: Callable) -> Callable:
    """Декоратор. Выводит время работы функции"""
    @functools.wraps(func)
    def wrapped(*args, **kwargs):
        cls_name = args[0].__class__.__name__ if args else 'UnknownClass'
        method_name = func.__name__
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f'Завершение {cls_name}.{method_name}. Время работы, {round(end - start, 3)}')
        return result
    return wrapped

def for_all_methods(decorator: Callable) -> Callable:
    """
    Декоратор класс.
    Получает другие декораторы и
    применяет их ко всем методам класса
    """
    @functools.wraps(decorator)
    def decorate(cls):
        for i_method in dir(cls):
            if i_method.startswith('__') is False:
                cur_method = getattr(cls, i_method)
                decorate_method = decorator(cur_method)
                setattr(cls, i_method, decorate_method)

        return cls
    return decorate

@log_methods("%b %d %Y - %H:%M:%S")
@for_all_methods(timer)
class A:
    def test_sum_1(self) -> int:
        print('Тут метод test_sum_1')
        number = 100
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])

        return result


@log_methods("%b %d %Y - %H:%M:%S")
@for_all_methods(timer)
class B(A):
    def test_sum_1(self):
        super().test_sum_1()
        print("Тут метод test_sum_1 у наследника")

    def test_sum_2(self):
        print("Тут метод test_sum_2 у наследника")
        number = 200
        result = 0
        for _ in range(number + 1):
            result += sum([i_num ** 2 for i_num in range(10000)])

        return result


my_obj = B()
my_obj.test_sum_1()
my_obj.test_sum_2()