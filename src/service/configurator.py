import json

import yaml
from loguru import logger
from pydantic import ValidationError

from src.schemas.settings import AppSettings, PresenceSettings, CoreSettings
from src.settings import settings
from src.utils import single_user_input, multiple_user_input
from src.const import Translation as locale


class AppConfigurator:

    @staticmethod
    def __normalize_settings_info(settings_vars: dict) -> dict:
        new_data = {}
        for key, value in settings_vars.items():
            new_data[key] = value['value']
        return new_data

    @property
    def get_current_manifest(self) -> dict | None:
        try:
            with open('release_manifest.json', 'r') as release_manifest_file:
                data = json.load(release_manifest_file)
                return data
        except FileNotFoundError:
            logger.info('release_manifest.json file not found')
            return None

    @property
    def get_latest_manifest(self) -> dict | None:
        try:
            with open('release_manifest_latest.json', 'r') as release_manifest_file:
                data = json.load(release_manifest_file)
                return data
        except FileNotFoundError:
            logger.info('release_manifest_latest.json file not found')
            return None

    @staticmethod
    @logger.catch
    def update_release_data(app_version: str) -> None:
        print(locale.update_manifest[settings.lang])
        try:
            with open('release_manifest_latest.json', 'r') as release_manifest_file:
                data = json.load(release_manifest_file)
                data['tag'] = app_version
            with open('release_manifest.json', 'w') as release_manifest_file:
                release_manifest_file.write(json.dumps(data, indent=4, ensure_ascii=True))
        except FileNotFoundError as e:
            logger.info('No release_manifest.json file found')
            logger.info('Creating new release manifest')
            data['tag'] = app_version
            with open('release_manifest.json', 'w') as release_manifest_file:
                release_manifest_file.write(json.dumps(data, indent=4, ensure_ascii=True))

    @staticmethod
    @logger.catch
    def __set_settings(settings_data: dict) -> None:
        print(locale.write_settings[settings.lang])
        with open('settings.yml', 'w', encoding='utf-8') as new_settings:
            yaml.dump(settings_data, new_settings, allow_unicode=True, sort_keys=False)

    @single_user_input(question=f'{locale.chose_lang[settings.lang]} (ru/en): ')
    def __configure_app_lang(self, lang: str) -> str:
        langs = {'ru', 'en'}
        if lang not in langs:
            print(locale.bad_lang[settings.lang])
            return self.__configure_app_lang()
        return lang

    @multiple_user_input(
        variants={
            'refresh_time': {'value': None, 'desc': f'{locale.refresh_time[settings.lang]} (секунды/seconds): '},
            'timer_mode': {'value': None, 'desc': f'{locale.timer_type[settings.lang]}: '},
            'show_zero_prestige': {'value': None, 'desc': f'{locale.zero_prestige[settings.lang]} (True/False): '},
        }
    )
    def __configure_app_presence(self, settings_vars) -> PresenceSettings:
        try:
            settings_data = self.__normalize_settings_info(settings_vars=settings_vars)
            validated = PresenceSettings(**settings_data)
            return validated
        except ValidationError as validation_err:
            validations_errors = validation_err.errors()[0]
            failed_field = validations_errors['loc'][0]
            failed_msg = validations_errors['msg']
            print(locale.validation_err[settings.lang])
            print(f'{locale.param_err[settings.lang]} -> {failed_field}')
            print(f'{locale.err_text[settings.lang]} -> {failed_msg}')
            return self.__configure_app_presence()

    @multiple_user_input(
        variants={
            'profiler': {'value': None, 'desc': f'{locale.enable_profiler[settings.lang]} (True/False): '},
            'log_folder_path': {'value': None, 'desc': f'{locale.relative_log_folder[settings.lang]} (../logs): '},
            'deque_search': {'value': True, 'desc': f'{locale.use_deque[settings.lang]} (True/False): '},
            'deque_max_depth': {'value': True, 'desc': f'{locale.deque_depth[settings.lang]} (int): '},
        }
    )
    def __configure_app_core(self, settings_vars) -> CoreSettings:
        try:
            settings_data = self.__normalize_settings_info(settings_vars=settings_vars)
            validated = CoreSettings(**settings_data)
            return validated
        except ValidationError as validation_err:
            validations_errors = validation_err.errors()[0]
            failed_field = validations_errors['loc'][0]
            failed_msg = validations_errors['msg']
            print(locale.validation_err[settings.lang])
            print(f'{locale.param_err[settings.lang]} -> {failed_field}')
            print(f'{locale.err_text[settings.lang]} -> {failed_msg}')
            return self.__configure_app_core()

    @single_user_input(question=f'{locale.install_app_settings[settings.lang]} (y/n): ')
    def configure_app(self, question) -> None:
        print(locale.configurate_app[settings.lang])
        if question == 'y':
            settings_data = {'settings': {}}
            lang = self.__configure_app_lang()
            presence_settings = self.__configure_app_presence().model_dump()
            core_settings = self.__configure_app_core().model_dump()
            settings_data['settings']['language'] = lang
            settings_data['settings']['presence'] = presence_settings
            settings_data['settings']['core'] = core_settings
            AppSettings(**settings_data)
            self.__set_settings(settings_data=settings_data)
            print('--------------------------')
        elif question == 'n':
            print(locale.skip_configurating[settings.lang])
            print('--------------------------')
        else:
            print(locale.chose_wrong_parameter[settings.lang])
            return self.configure_app()
