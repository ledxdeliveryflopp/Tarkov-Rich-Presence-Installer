from loguru import logger

from src.service.selector import CoreService


def install():
    selector = CoreService()
    selector.check_app_versions_and_install()


# Конфигурация приложения - DONE
# Глянуть пути
# Протестить с версионностью приложения
# Убирать автозапуск при обновлении
# Восстановление по манифесту
# самообновление
# Выкачивать манифест с гита
# Проверка что есть обнова приложухи(на ее стороне)
if __name__ == '__main__':
    logger.remove()
    logger.add('installer_{time}.log', format='{time} {level}: {message}', level='DEBUG')
    install()
