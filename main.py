import sys

from loguru import logger

from src.service.selector import CoreService


@logger.catch
def install():
    selector = CoreService()
    selector.check_app_versions_and_install()


def parse_params() -> bool:
    parameters = sys.argv[1:]
    logger.debug(f'start params -> {parameters}')
    if parameters:
        for param in parameters:
            if param == '--debug':
                return True
    else:
        return False


if __name__ == '__main__':
    debug = parse_params()
    if debug is False:
        logger.remove()
    logger.add('installer_{time}.log', format='{time} {level}: {message}', level='DEBUG')
    install()
