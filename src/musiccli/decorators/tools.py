"""Декораторы для логирования, подсчёта вызовов и повторных попыток (Задание 2 ЛР 8)."""

import functools
from typing import Callable

def log_calls(func: Callable) -> Callable:
    """Декоратор, логирующий вызовы функции: имя, аргументы и результат."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args}, {kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
        return result
    return wrapper

def count_calls(func: Callable) -> Callable:
    """Декоратор, считающий количество вызовов через атрибут func.call_count."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)
    wrapper.call_count = 0
    return wrapper

def retry(times: int = 3) -> Callable:
    """Декоратор с параметром: повторяет вызов до times раз при возникновении исключения."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exc = e
            raise last_exc
        return wrapper
    return decorator
