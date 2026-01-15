import ctypes
import os
import sys
import time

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
                optional = value.get('optional', None)
                if optional:
                    logger.info(f'Check optional param -> {optional}')
                    parent_value = optional['parent']
                    condition = eval(optional['condition'])
                    logger.debug(f'Condition -> {condition}')
                    variants[key]['value'] = condition
                    continue
                question = value['desc']
                user_input = input(f'{question}')
                variants[key]['value'] = user_input
            return func(self, variants, *args, **kwargs)
        return wrapper
    return decorator


def clear_console(func):
    def wrapper(*args, **kwargs):
        text = '.....'
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.7)
        os.system('cls' if os.name == 'nt' else 'clear')
        result = func(*args, **kwargs)
        time.sleep(4)
        os.system('cls' if os.name == 'nt' else 'clear')
        logger.debug(f'Clear console after calling -> {func.__name__}')
        return result
    return wrapper


@logger.catch
def calculate_upload_size(size: int) -> float:
    return size / 1048576


@logger.catch
def get_sha256(sha_hash: str) -> str:
    return sha_hash.replace('sha256:', '')


@logger.catch
def get_user_is_admin() -> bool:
    logger.info('Checking user is admin')
    try:
        data = ctypes.windll.shell32.IsUserAnAdmin()
        logger.info(f'Check result -> {data}')
        return data
    except Exception as e:
        logger.error(e)
        return False
