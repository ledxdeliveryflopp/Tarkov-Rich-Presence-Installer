import subprocess

from win32com import client
from loguru import logger

from src.service.task_creater import create_schedule_xml
from src.settings import settings
from src.utils import registry_handler, clear_console
from src.const import Translation as locale, Updater


class WinRegistryService:

    @logger.catch
    @registry_handler(question=f'{locale.add_to_startup[settings.lang]} (y/n): ', app_name=Updater.registry_key)
    @clear_console
    def add_to_registry(self, question, app_name) -> None:
        print(locale.install_autostart[settings.lang])
        allowed_actions = {'y', 'n'}
        if question in allowed_actions:
            if question == 'y':
                if settings.user_is_admin is False:
                    logger.info('User dont have admin rights')
                    print(locale.need_permission[settings.lang])
                    return
                logger.info('User is admin')
                xml_path = create_schedule_xml(app_name=app_name)
                cmd = ["schtasks", "/Create", "/XML", xml_path, "/TN", app_name, "/F"]
                logger.info(f'Add task command -> {" ".join(cmd)}')

                try:
                    result = subprocess.run(cmd, capture_output=True, check=True)

                    result.stdout.decode('utf-8', errors='replace')
                except subprocess.CalledProcessError as e:
                    error_message = e.stderr
                    if isinstance(error_message, bytes):
                        decoded_message = error_message.decode('utf-8', errors='replace')
                    else:
                        decoded_message = error_message
                    logger.error(decoded_message)
                    print('Ошибка')
            else:
                return
        else:
            return self.add_to_registry()

    @logger.catch
    @clear_console
    def delete_startup(self):
        print(locale.delete_register_key[settings.lang])
        logger.info('Deleting Register Key')
        scheduler = client.Dispatch("Schedule.Service")
        scheduler.Connect()
        try:
            scheduler.GetFolder("\\").DeleteTask(Updater.registry_key, 0)
            logger.info(f'Task -> {Updater.registry_key} deleted!')
        except Exception as e:
            logger.error(e)
            print('Error')
