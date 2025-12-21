import httpx
from loguru import logger


def single_user_input(question: str):
    def decorator(func):
        def wrapper(self, *args, **kwargs):
            user_input = input(f'{question}')
            result = func(self, user_input, *args, **kwargs)
            return result
        return wrapper
    return decorator


def registry_handler(question: str, app_name: str):
    def decorator(func):
        def wrapper(self, *args, **kwargs):
            user_input = input(f'{question}')
            result = func(self, user_input, app_name, *args, **kwargs)
            return result
        return wrapper
    return decorator


def multiple_user_input(variants: dict):
    def decorator(func):
        def wrapper(self, *args, **kwargs):
            for key, value in variants.items():
                question = value['desc']
                user_input = input(f'{question}')
                variants[key]['value'] = user_input
            return func(self, variants, *args, **kwargs)
        return wrapper
    return decorator


@logger.catch
def calculate_upload_size(size: int) -> float:
    return size / 1048576
