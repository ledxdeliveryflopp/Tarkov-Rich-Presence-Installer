from enum import StrEnum


class GitHub(StrEnum):

    GITHUB_API: str = 'https://api.github.com/repos/'
    GITHUB_OWNER: str = 'ledxdeliveryflopp'
    GITHUB_REPO: str = 'Tarkov-Rich-Presence'
    GITHUB_INSTALLER_REPO: str = 'Tarkov-Rich-Presence-Installer'


class Translation:

    allowed_langs: set = {'ru_RU', 'en_US', 'en_GB'}
    current_installer_ver: dict = {
        'en_US': 'Current installer version',
        'en_GB': 'Current installer version',
        'ru_RU': 'Текущая версия установщика',
    }
    required_installer_ver: dict = {
        'en_US': 'Required minimal installer version',
        'en_GB': 'Required minimal installer version',
        'ru_RU': 'Требуемая минимальная версия',
    }
    current_app_ver: dict = {
        'en_US': '======>Current installer version',
        'en_GB': '======>Current installer version',
        'ru_RU': '======>Текущая версия приложения',
    }
    latest_app_ver: dict = {
        'en_US': '======>Latest app version',
        'en_GB': '======>Latest app version',
        'ru_RU': '======>Последняя версия приложения',
    }
    install_installer: dict = {
        'en_US': '======>Install installer',
        'en_GB': '======>Install installer',
        'ru_RU': '======>Установить установщик'
    }
    delete_register_key: dict = {
        'en_US': '======>Delete autostart...',
        'en_GB': '======>Delete autostart...',
        'ru_RU': '======>Удаление автозапуска...',
    }
    empty_register_key: dict = {
        'en_US': 'Autostart key is empty, skipping',
        'en_GB': 'Autostart key is empty, skipping',
        'ru_RU': 'Отсутствует ключ регистра, пропускаем..',
    }
    install_autostart: dict = {
        'en_US': 'Add autostart...',
        'en_GB': 'Add autostart...',
        'ru_RU': 'Устанавливаем ключ регистра...',
    }
    get_manifest_url: dict = {
        'en_US': '======>Getting manifest url for downloading last version',
        'en_GB': '======>Getting manifest url for downloading last version',
        'ru_RU': '======>Получение url для скачивания манифеста актуальной версии',
    }
    downloading_manifest: dict = {
        'en_US': '----DOWNLOADING-MANIFEST----',
        'en_GB': '----DOWNLOADING-MANIFEST----',
        'ru_RU': '----СКАЧИВАНИЕ-МАНИФЕСТА----',
    }
    get_latest_release: dict = {
        'en_US': '======>Getting latest release info',
        'en_GB': '======>Getting latest release info',
        'ru_RU': '======>Получение информации о актуальной версии'
    }
    app_manifest_dont_found: dict = {
        'en_US': '======>App manifest dont found',
        'en_GB': '======>App manifest dont found',
        'ru_RU': '======>Манифест приложения не найден',
    }
    get_releases_list: dict = {
        'en_US': '======>Getting list of releases',
        'en_GB': '======>Getting list of releases',
        'ru_RU': '======>Получение списка релизов',
    }
    current_version: dict = {
        'en_US': '======>Current version',
        'en_GB': '======>Current version',
        'ru_RU': '======>Текущая версия',
    }
    actual_version: dict = {
        'en_US': '======>Actual version',
        'en_GB': '======>Actual version',
        'ru_RU': '======>Актуальная версия',
    }
    installed_last_ver: dict = {
        'en_US': '======>Installed last version',
        'en_GB': '======>Installed last version',
        'ru_RU': '======>Установлена последняя версия',
    }
    press_any_button: dict = {
        'en_US': '======>Press any button',
        'en_GB': '======>Press any button',
        'ru_RU': '======>Нажмите любую клавишу',
    }
    release_list: dict = {
        'en_US': '----Release-list----',
        'en_GB': '----Release-list----',
        'ru_RU': '----СПИСОК-РЕЛИЗОВ----',
    }
    end_release_list: dict = {
        'en_US': '----End-Release-list----',
        'en_GB': '----End-Release-list----',
        'ru_RU': '----КОНЕЦ-СПИСКА-РЕЛИЗОВ----',
    }
    latest_release: dict = {
        'en_US': '----Latest-release----',
        'en_GB': '----Latest-release----',
        'ru_RU': '----ПОСЛЕДНИЙ-РЕЛИЗ----',
    }
    select_release: dict = {
        'en_US': '======>Select release',
        'en_GB': '======>Select release',
        'ru_RU': '======>Выберите релиз',
    }
    bad_release_select: dict = {
        'en_US': '======>Bad release index',
        'en_GB': '======>Bad release index',
        'ru_RU': '======>Выбран не верный индекс релиза',
    }
    installation: dict = {
        'en_US': '----INSTALL----',
        'en_GB': '----INSTALL----',
        'ru_RU': '----УСТАНОВКА----',
    }
    release_downloaded_to: dict = {
        'en_US': 'Release archive downloaded to',
        'en_GB': 'Release archive downloaded to',
        'ru_RU': 'Файл релиза скачан в',
    }
    installation_complete: dict = {
        'en_US': '----Installation-complete----',
        'en_GB': '----Installation-complete----',
        'ru_RU': '----УСТАНОВКА-ЗАВЕРШЕННА----',
    }
    release_data: dict = {
        'en_US': {
            'tag': 'Tag',
            'author': 'Author',
            'created': 'Created',
            'release_url': 'Release url',
            'description': 'Description',
            'size': 'Download size',
        },
        'en_GB': {
            'tag': 'Tag',
            'author': 'Author',
            'created': 'Created',
            'release_url': 'Release url',
            'description': 'Description',
            'size': 'Download size',
        },
        'ru_RU': {
            'tag': 'Версия',
            'author': 'Автор',
            'created': 'Создан',
            'release_url': 'URL релиза',
            'description': 'Описание',
            'size': 'Размер загрузки',
        }
    }
    chose_wrong_parameter: dict = {
        'en_US': '======>Chose wrong parameter',
        'en_GB': '======>Chose wrong parameter',
        'ru_RU': '======>Выбран не верный параметр',
    }
    copy_release: dict = {
        'en_US': '--Copy release...',
        'en_GB': '--Copy release...',
        'ru_RU': '--Копирование релиза...',
    }
    file_name: dict = {
        'en_US': '======>File',
        'en_GB': '======>File',
        'ru_RU': '======>Файл',
    }
    copied_to: dict = {
        'en_US': 'Copied to',
        'en_GB': 'Copied to',
        'ru_RU': 'Скопирован в'
    }
    hash_success: dict = {
        'en_US': '======>Hash compare success',
        'en_GB': '======>Hash compare success',
        'ru_RU': '======>Сравнение хэш-суммы успешно',
    }
    hash_mismatch: dict = {
        'en_US': '======>Hash mismatch',
        'en_GB': '======>Hash mismatch',
        'ru_RU': '======>хэш-сумма не верна',
    }
    archive_hash: dict = {
        'en_US': '======>Hash downloaded archive',
        'en_GB': '======>Hash downloaded archive',
        'ru_RU': '======>Хэш скачанного архива'
    }
    git_hash: dict = {
        'en_US': '======>Hash from github',
        'en_GB': '======>Hash from github',
        'ru_RU': '======>Хэш с GitHub'
    }
    copy_manifest: dict = {
        'en_US': '======>Copy manifest file',
        'en_GB': '======>Copy manifest file',
        'ru_RU': '======>Копирование манифеста релиза...'
    }
    manifest: dict = {
        'en_US': 'Manifest file',
        'en_GB': 'Manifest file',
        'ru_RU': 'Файл манифеста'
    }
    configurate_app: dict = {
        'en_US': '----Configurate-app----',
        'en_GB': '----Configurate-app----',
        'ru_RU': '----УСТАНОВКА-НАСТРОЕК----',
    }
    skip_configurating: dict = {
        'en_US': '======>Skip app config',
        'en_GB': '======>Skip confirmation',
        'ru_RU': '======>Пропуск установки настроек',
    }
    install_app_settings: dict = {
        'en_US': 'Configurate app settings?',
        'en_GB': 'Configurate app settings?',
        'ru_RU': 'Изменить настройки приложения?'
    }
    update_manifest: dict = {
        'en_US': '======>Updating manifest file',
        'en_GB': '======>Updating manifest file',
        'ru_RU': '======>Запись манифеста о версии',
    }
    write_settings: dict = {
        'en_US': 'Writing settings',
        'en_GB': 'Writing settings',
        'ru_RU': 'Запись настроек в файл'
    }
    chose_lang: dict = {
        'en_US': '======>Chose app language',
        'en_GB': '======>Chose app language',
        'ru_RU': '======>Выберите язык приложения',
    }
    bad_lang: dict = {
        'en_US': '======>Chose bad language',
        'en_GB': '======>Chose bad language',
        'ru_RU': '======>Выбран недоступный язык'
    }
    refresh_time: dict = {
        'en_US': '======>Refresh status time',
        'en_GB': '======>Refresh status time',
        'ru_RU': '======>Время обновления статуса'
    }
    zero_prestige: dict = {
        'en_US': '======>Show zero prestige',
        'en_GB': '======>Show zero prestige',
        'ru_RU': '======>Показывать нулевой престиж',
    }
    validation_err: dict = {
        'en_US': 'Validation error',
        'en_GB': 'Validation error',
        'ru_RU': 'Ошибка валидации',
    }
    param_err: dict = {
        'en_US': 'Error in parameter',
        'en_GB': 'Error in parameter',
        'ru_RU': 'Ошибка в параметре',
    }
    err_text: dict = {
        'en_US': 'Error',
        'en_GB': 'Error',
        'ru_RU': 'Ошибка',
    }
    enable_profiler: dict = {
        'en_US': '======>Enable profiler?',
        'en_GB': '======>Enable profiler?',
        'ru_RU': '======>Включить профилирование?',
    }
    relative_log_folder: dict = {
        'en_US': '======>Relative log folder path',
        'en_GB': '======>Relative log folder path',
        'ru_RU': '======>Относительный путь к папке с логами игры',
    }
    use_deque: dict = {
        'en_US': '======>Use optimized search?',
        'en_GB': '======>Use optimized search?',
        'ru_RU': '======>Использовать оптимизированный поиск?',
    }
    deque_depth: dict = {
        'en_US': '======>Optimized search depth',
        'en_GB': '======>Optimized search depth',
        'ru_RU': '======>Глубина оптимизированного поиска',
    }
    add_to_startup: dict = {
        'en_US': '======>Add to startup?',
        'en_GB': '======>Add to startup?',
        'ru_RU': '======>Добавить в автозапуск?',
    }
    startup_dont_support: dict = {
        'en_US': '--This version dont support startup',
        'en_GB': '--This version dont support startup',
        'ru_RU': '--Эта версия не поддерживает автозапуск',
    }
    startup_update: dict = {
        'en_US': '======>Start updated',
        'en_GB': '======>Start updated',
        'ru_RU': '======>Автозапуск добавлен',
    }
    startup_update_failed: dict = {
        'en_US': '--Error while adding new registry key',
        'en_GB': '--Error while adding new registry key',
        'ru_RU': '--Ошибка при добавлении автозапуска',
    }
    need_permission: dict = {
        'en_US': '--Need admin permission',
        'en_GB': '--Need admin permission',
        'ru_RU': '--Нужны права администратора',
    }
    install: dict = {
        'en_US': '======>Install?',
        'en_GB': '======>Install?',
        'ru_RU': '======>Установить?'
    }
    calculate_hash: dict = {
        'en_US': '--Calculate hash...',
        'en_GB': '--Calculate hash...',
        'ru_RU': '--Вычесление хэш-суммы...',
    }
    app_unpack: dict = {
        'en_US': '--App unpacking to',
        'en_GB': '--App unpacking to',
        'ru_RU': '--Приложение распаковывается в'
    }
    success_unpack: dict = {
        'en_US': '--Success unpacking to',
        'en_GB': '--Success unpacking to',
        'ru_RU': '--Приложение успешно распаковано в'
    }
    unexpected_err: dict = {
        'en_US': 'Unexpected error',
        'en_GB': 'Unexpected error',
        'ru_RU': 'Произошла неизвестная ошибка'
    }
    bad_archive: dict = {
        'en_US': 'Bad archive',
        'en_GB': 'Bad archive',
        'ru_RU': 'Архив поврежден или имеет не верный формат',
    }


class Updater(StrEnum):

    version: str = '1.1.1'
    registry_key: str = 'EFTDRP'
    minimal_startup_support: str = '0.1.7'
