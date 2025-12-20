import os
import sys
import winreg as reg

from loguru import logger


def add_to_autostart(app_name: str):
    # Получение пути к исполняемому файлу
    # exe_path = os.path.abspath(sys.executable)
    script_directory = os.path.dirname(os.path.abspath(__file__))
    # Получение родительской директории
    parent_directory = os.path.abspath(os.path.join(script_directory, os.pardir))
    exe_path = os.path.join(parent_directory, 'main.py')

    # Определение ключа реестра
    key = r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run'

    logger.info(f'Add new registry key -> {app_name}')

    try:
        # Открытие ключа реестра
        with reg.OpenKey(reg.HKEY_CURRENT_USER, key, 0, reg.KEY_SET_VALUE) as registry_key:
            # Добавление записи о программе в автозагрузку
            reg.SetValueEx(registry_key, 'app_name', 0, reg.REG_SZ, exe_path)

        logger.info('registry key added')
    except Exception as e:
        print(f"Ошибка: {e}")


def remove_from_autostart(app_name):
    # Определение ключа реестра для автозагрузки
    key = r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run'

    logger.info(f'Remove registry key -> {app_name}')
    try:
        # Открытие ключа реестра
        with reg.OpenKey(reg.HKEY_CURRENT_USER, key, 0, reg.KEY_SET_VALUE) as registry_key:
            # Удаление записи о программе из автозагрузки
            reg.DeleteValue(registry_key, app_name)

        logger.info('registry key removed')
    except FileNotFoundError:
        print(f"Запись '{app_name}' не найдена в автозагрузке.")
    except Exception as e:
        print(f"Ошибка: {e}")


if __name__ == '__main__':
    app_name = 'EftDiscordRPC'
    add_to_autostart(app_name=app_name)
    remove_from_autostart(app_name=app_name)
