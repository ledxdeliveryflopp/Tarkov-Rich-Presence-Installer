import argparse
import os.path
import time

from loguru import logger

from src.service.selector import CoreService
from src.settings import settings
from src.utils import get_user_is_admin


@logger.catch
def install(install_dir: str):
    selector = CoreService()
    if params:
        print(f'Install dir -> {install_dir}')
        time.sleep(3)
        selector.install_app_to_path(install_dir=install_dir)
    else:
        selector.check_app_versions_and_install()


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()

    parser.add_argument('--install-path', type=str, help='Папка установки', required=False)

    args = parser.parse_args()
    return args


def parse_params() -> str | None:
    parameters = parse_args()
    install_dir = parameters.install_path
    logger.debug(f'start params -> {parameters}')
    if parameters:
        if install_dir:
            return install_dir
    else:
        return None


if __name__ == '__main__':
    logger.remove()
    logger.add('installer_{time}.log', format='{time} {level}: {message}', level='DEBUG')
    params = parse_params()
    try:
        user_is_admin = get_user_is_admin()
        if user_is_admin:
            logger.info('User is admin')
            settings.user_is_admin = True
        else:
            logger.info('User is not admin')
            settings.user_is_admin = False
        install(install_dir=params)
    finally:
        task_exist = os.path.exists('task.xml')
        if task_exist is True:
            logger.info('remove schedule xml')
            os.remove('task.xml')
