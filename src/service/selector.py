import os
import sys
import webbrowser

from packaging.version import Version
from loguru import logger

from src import const
from src.const import Updater
from src.service.installer import Installer
from src.const import Translation as locale
from src.service.releases import ReleasesService
from src.settings import settings


class CoreService(ReleasesService, Installer):

    def __init__(self):
        super().__init__()
        self.modes: dict = {1: 'list', 2: 'latest'}

    @logger.catch
    def check_required_installer_version(self, required_installer_ver: str) -> None:
        print('======>Проверка версии установочника')
        current_version = Updater.version
        print(f'{locale.current_installer_ver[settings.lang]} -> {current_version}')
        print(f'{locale.required_installer_ver[settings.lang]} -> {required_installer_ver}')
        logger.info(f'required installer version: {required_installer_ver}')
        logger.info(f'current installer version: {const.Updater.version}')
        if Version(current_version) < Version(required_installer_ver):
            logger.info(f'current installer version < required installer version')
            print(f'{locale.required_installer_ver[settings.lang]} >= {required_installer_ver}')
            user_quest = input(f'{locale.install_installer[settings.lang]} {required_installer_ver}(y/n): ')
            if user_quest == 'y':
                release = self.get_installer_version_release(version=required_installer_ver)
                html_url = release.html_url
                webbrowser.open(html_url)
                sys.exit(0)
            else:
                sys.exit(0)

    @logger.catch
    def compare_apps_version(self, current_version: str, latest_version: str) -> bool:
        print(f'{locale.current_app_ver[settings.lang]} -> {current_version}')
        print(f'{locale.latest_app_ver[settings.lang]} -> {latest_version}')
        logger.info(f'current app version -> {current_version}')
        logger.info(f'latest app version -> {current_version}')
        if Version(current_version) < Version(latest_version):
            logger.info('current app version < latest version')
            return True
        else:
            logger.info('current app version > latest version')
            return False

    @logger.catch
    def install_app_to_path(self, install_dir: str) -> None:
        current_app_manifest = self.get_manifest_data(manifest_path=rf'{install_dir}/release_manifest.json')
        if current_app_manifest:
            current_version = current_app_manifest['tag']
            latest_release = self.get_latest_release()
            url, size = self.get_release_manifest_data(release_assets=latest_release.assets)
            logger.debug(f'release manifest data, url -> {url}, size -> {size}')
            self.download_app_manifest(manifest_url=url, install_dir=install_dir, size=size)
            release_manifest_data = self.get_manifest_data(manifest_path=rf'{install_dir}/release_manifest_latest.json')
            if not release_manifest_data:
                print('Bad release manifest')
                exit_input = input(locale.press_any_button[settings.lang])
                if exit_input:
                    sys.exit(1)
            latest_version = release_manifest_data['tag']
            compare_results = self.compare_apps_version(current_version=current_version, latest_version=latest_version)
            if compare_results is False:
                print(locale.installed_last_ver[settings.lang])
                input(locale.press_any_button[settings.lang])
                os.remove(rf'{install_dir}/release_manifest_latest.json')
                sys.exit(1)
            self.show_latest_release(release_data=latest_release)
            required_installer = release_manifest_data['installer_required']
            self.check_required_installer_version(required_installer)
            latest_startup_support = release_manifest_data['startup_support']
            print(locale.installation[settings.lang])
            self.install_selected_release(
                release_data=latest_release,
                startup_support=latest_startup_support,
                install_dir=install_dir,
            )
            return None
        else:
            print(locale.app_manifest_dont_found[settings.lang])
            print(locale.get_releases_list[settings.lang])
            release_data = self.select_app_release_from_list()
            logger.info(f'selected release version -> {release_data.tag_name}')
            logger.info(f'minimal version for startup support -> {Updater.minimal_startup_support}')
            if Version(release_data.tag_name) < Version(Updater.minimal_startup_support):
                logger.info('selected version dont support startup')
                startup_support = False
            else:
                startup_support = True
            url, size = self.get_release_manifest_data(release_assets=release_data.assets)
            if not url:
                print('Нет манифеста')
                exit_input = input(locale.press_any_button[settings.lang])
                if exit_input:
                    sys.exit(1)
            self.download_app_manifest(manifest_url=url, size=size, install_dir=install_dir)
            release_manifest_data = self.get_manifest_data(manifest_path=rf'{install_dir}/release_manifest_latest.json')
            if not release_manifest_data:
                print('Bad release manifest')
                exit_input = input(locale.press_any_button[settings.lang])
                if exit_input:
                    sys.exit(1)
            required_installer_ver = release_manifest_data['installer_required']
            self.check_required_installer_version(required_installer_ver)
            print(locale.installation[settings.lang])
            self.install_selected_release(
                release_data=release_data, startup_support=startup_support, install_dir=install_dir,
            )
            return None

    @logger.catch
    def check_app_versions_and_install(self) -> None:
        current_app_manifest = self.get_manifest_data(manifest_path='release_manifest.json')
        if current_app_manifest:
            current_version = current_app_manifest['tag']
            latest_release = self.get_latest_release()
            url, size = self.get_release_manifest_data(release_assets=latest_release.assets)
            logger.debug(f'release manifest data, url -> {url}, size -> {size}')
            self.download_app_manifest(manifest_url=url, size=size)
            release_manifest_data = self.get_manifest_data(manifest_path='release_manifest_latest.json')
            if not release_manifest_data:
                print('Bad release manifest')
                exit_input = input(locale.press_any_button[settings.lang])
                if exit_input:
                    sys.exit(1)
            latest_version = release_manifest_data['tag']
            compare_results = self.compare_apps_version(current_version=current_version, latest_version=latest_version)
            if compare_results is False:
                print(locale.installed_last_ver[settings.lang])
                input(locale.press_any_button[settings.lang])
                os.remove('release_manifest_latest.json')
                sys.exit(1)
            self.show_latest_release(release_data=latest_release)
            required_installer = release_manifest_data['installer_required']
            self.check_required_installer_version(required_installer)
            latest_startup_support = release_manifest_data['startup_support']
            print(locale.installation[settings.lang])
            self.install_selected_release(release_data=latest_release, startup_support=latest_startup_support)
            return None
        else:
            print(locale.app_manifest_dont_found[settings.lang])
            print(locale.get_releases_list[settings.lang])
            release_data = self.select_app_release_from_list()
            logger.info(f'selected release version -> {release_data.tag_name}')
            logger.info(f'minimal version for startup support -> {Updater.minimal_startup_support}')
            if Version(release_data.tag_name) < Version(Updater.minimal_startup_support):
                logger.info('selected version dont support startup')
                startup_support = False
            else:
                startup_support = True
            url, size = self.get_release_manifest_data(release_assets=release_data.assets)
            if not url:
                print('Нет манифеста')
                exit_input = input(locale.press_any_button[settings.lang])
                if exit_input:
                    sys.exit(1)
            self.download_app_manifest(manifest_url=url, size=size)
            release_manifest_data = self.get_manifest_data(manifest_path='release_manifest_latest.json')
            if not release_manifest_data:
                print('Bad release manifest')
                exit_input = input(locale.press_any_button[settings.lang])
                if exit_input:
                    sys.exit(1)
            required_installer_ver = release_manifest_data['installer_required']
            self.check_required_installer_version(required_installer_ver)
            print(locale.installation[settings.lang])
            self.install_selected_release(release_data=release_data, startup_support=startup_support)
            return None
