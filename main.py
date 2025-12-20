from loguru import logger

from src.service.selector import CoreService


def install():
    selector = CoreService()
    selector.check_app_versions_and_install()


if __name__ == '__main__':
    logger.remove()
    logger.add('installer_{time}.log', format='{time} {level}: {message}', level='DEBUG')
    install()
