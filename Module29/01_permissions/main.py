# TODO здесь писать код
from functools import wraps
from typing import Callable

def check_permission(required_permission: str) -> Callable:
    """
    Декоратор с параметром required_permission (строка).
    Возвращает декоратор, который оборачивает функцию
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        def wrapper(*args, **kwargs):
            if required_permission not in user_permissions:
                raise PermissionError(f"Отказано в доступе. Не хватает права: {required_permission}")
            return func(*args, **kwargs)
        return wrapper
    return decorator

@check_permission('admin')
def delete_site() -> None:
    print('Удаляем сайт')

@check_permission('user_1')
def add_comment() -> None:
    print('Добавляем комментарий')


user_permissions = ['admin']
delete_site()
add_comment()