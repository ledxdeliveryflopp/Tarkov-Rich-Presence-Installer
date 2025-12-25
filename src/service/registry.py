import os
import winreg as reg

from loguru import logger

from src.settings import settings
from src.utils import registry_handler, clear_console
from src.const import Translation as locale, Updater


class WinRegistryService:

    @logger.catch
    @registry_handler(question=f'{locale.add_to_startup[settings.lang]} (y/n): ', app_name=Updater.registry_key)
    @clear_console
    def add_to_registry(self, question, app_name: str) -> None:
        logger.error('Add registry key')
        print(locale.install_autostart[settings.lang])
        allowed_actions = {'y', 'n'}
        if question in allowed_actions:
            if question == 'y':
                script_directory = os.getcwd()
                app_exe = rf'{script_directory}\EFTDRP.exe'
                registry_key = r'SOFTWARE\Microsoft\Windows\CurrentVersion\Run'
                logger.info(f'Add new registry key -> {app_name}')
                try:
                    with reg.OpenKey(reg.HKEY_CURRENT_USER, registry_key, 0, reg.KEY_SET_VALUE) as registry_key:
                        reg.SetValueEx(registry_key, app_name, 0, reg.REG_SZ, app_exe)
                    logger.info('registry key added')
                    print(locale.startup_update[settings.lang])
                except PermissionError:
                    logger.error(f'Permission denied: {app_name}')
                    print(locale.need_permission[settings.lang])
                except Exception as e:
                    logger.error(e)
                    print(locale.startup_update_failed[settings.lang])
            else:
                return
        else:
            return self.add_to_registry()

    @logger.catch
    @clear_console
    def delete_startup(self):
        print(locale.delete_register_key[settings.lang])
        try:
            registry_key = reg.OpenKey(reg.HKEY_CURRENT_USER, Updater.registry_key, 0, reg.KEY_WRITE)
            reg.DeleteKey(registry_key, "")
        except FileNotFoundError:
            print(locale.empty_register_key[settings.lang])
            logger.warning(f'Key -> {Updater.registry_key} not found')
            return
        except PermissionError:
            print(locale.need_permission[settings.lang])
        finally:
            # Закрываем ключ реестра
            try:
                reg.CloseKey(registry_key)
            except:
                pass
