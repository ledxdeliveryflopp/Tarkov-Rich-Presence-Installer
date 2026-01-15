import locale

from loguru import logger

from src.const import Translation


class Settings:

    def __init__(self):
        self.lang: str = self.set_system_locale()
        self.user_is_admin = None

    @staticmethod
    @logger.catch
    def set_system_locale() -> str:
        current_locale = locale.getdefaultlocale()
        language, _ = current_locale
        if language in Translation.allowed_langs:
            return language
        else:
            return 'en_US'


settings = Settings()
