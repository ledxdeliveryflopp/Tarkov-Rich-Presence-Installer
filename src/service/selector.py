import os
import sys
import webbrowser

from packaging.version import Version
from loguru import logger

from src.const import Updater
from src.schemas.repos import ReleasesList, ReleaseSchemas, ReleaseAssetSchemas
from src.service.api import GitHubApi
from src.service.configurator import AppConfigurator
from src.service.registry import WinRegistryService
from src.const import Translation as locale
from src.settings import settings
from src.utils import calculate_upload_size


class CoreService(GitHubApi, WinRegistryService, AppConfigurator):

    def __init__(self):
        super().__init__()
        self.modes: dict = {1: 'list', 2: 'latest'}

    @logger.catch
    def check_required_installer_version(self, required_installer_ver: str) -> None:
        current_version = Updater.version
        if Version(current_version) < Version(required_installer_ver):
            print(
                f'{locale.current_installer_ver[settings.lang]} -> {current_version},'
                f' {locale.required_installer_ver[settings.lang]} >= {required_installer_ver}',
            )
            user_quest = input(f'{locale.install_installer[settings.lang]} {required_installer_ver}(y/n): ')
            if user_quest == 'y':
                release = self.get_installer_version_release(version=required_installer_ver)
                html_url = release.html_url
                webbrowser.open(html_url)
                sys.exit(0)
            else:
                sys.exit(0)

    @staticmethod
    @logger.catch
    def get_release_manifest_url(release_assets: list[ReleaseAssetSchemas]) -> (str, str):
        print(locale.get_manifest_url[settings.lang])
        for data in release_assets:
            if data.name == 'release_manifest.json' and data.content_type == 'application/json':
                return data.browser_download_url, data.size

    @logger.catch
    def check_app_versions_and_install(self) -> None:
        latest_release = self.get_latest_release()
        release_assets = latest_release.assets
        manifest_download_url, size = self.get_release_manifest_url(release_assets=release_assets)
        manifest_file_path = self.download_release_file(
            asset_url=manifest_download_url, size=size, suffix='.json',
        )
        self.copy_app_manifest(asset_path=manifest_file_path, suffix='.json')
        latest_app_manifest = self.get_latest_manifest
        required_installer = latest_app_manifest['installer_required']
        latest_version = latest_app_manifest['tag']
        latest_startup_support = latest_app_manifest['startup_support']
        current_app_manifest = self.get_current_manifest
        if current_app_manifest:
            current_version = current_app_manifest['tag']
        else:
            print(locale.app_manifest_dont_found[settings.lang])
            print(locale.get_releases_list[settings.lang])
            release_data = self.select_app_release_from_list()
            if Version(release_data['tag']) < Version(Updater.minimal_startup_support):
                startup_support = False
            else:
                startup_support = True
            self.install_app_selected_release(release_data=release_data, startup_support=startup_support)
            return None
        if Version(current_version) < Version(latest_version):
            print(f'{locale.current_version[settings.lang]} -> {current_version},'
                  f' {locale.actual_version[settings.lang]} -> {latest_version}')
            self.check_required_installer_version(required_installer_ver=required_installer)
            release_data = self.__show_app_latest_release(release_data=latest_release)
            self.install_app_selected_release(release_data=release_data, startup_support=latest_startup_support)
        else:
            print(f'{locale.current_version[settings.lang]} -> {current_version},'
                  f' {locale.actual_version[settings.lang]} -> {latest_version}')
            print(locale.installed_last_ver[settings.lang])
            input(locale.press_any_button[settings.lang])
            sys.exit(0)

    @logger.catch
    def __get_app_release_list(self, releases_list: ReleasesList) -> (dict, int):
        print(locale.release_list[settings.lang])
        data = reversed(releases_list.root)
        info = {}
        release_count = 0
        for release_data in data:
            html_url = release_data.html_url
            author = release_data.author.login
            tag = release_data.tag_name
            description = release_data.body
            create_date = release_data.created_at
            download_url = release_data.assets[0].browser_download_url
            asset_size = release_data.assets[0].size
            asset_mb_size = calculate_upload_size(size=asset_size)
            asset_sha256 = release_data.assets[0].digest.replace('sha256:', '')
            create_date_formated = f'{create_date.date()} {create_date.time()}({create_date.tzinfo})'
            print(f'{release_count}: {locale.release_data[settings.lang]['tag']} -> {tag}')
            print(f'{release_count}: {locale.release_data[settings.lang]['author']} -> {author}')
            print(f'{release_count}: {locale.release_data[settings.lang]['created']} -> {create_date_formated}')
            print(f'{locale.release_data[settings.lang]['size']} -> {asset_mb_size:.2f} MB')
            print(f'{release_count}: {locale.release_data[settings.lang]['release_url']} -> {html_url}')
            print(f'{release_count}: {locale.release_data[settings.lang]['description']} -> \n{description}')
            print('##########################')
            release_info = {
                'tag': tag,
                'author': author,
                'create_date': create_date.isoformat(),
                'download_url': download_url,
                'asset_size': asset_size,
                'asset_sha256': asset_sha256,
            }
            info[release_count] = release_info
            release_count += 1
        print(locale.end_release_list[settings.lang])
        return info, release_count - 1

    @logger.catch
    def select_app_release_from_list(self) -> dict:
        releases_list = self.get_releases_list()
        releases, count = self.__get_app_release_list(releases_list=releases_list)
        while True:
            selected_release = int(input(f'{locale.select_release[settings.lang]}[0|{count}]: '))
            release = releases.get(selected_release, None)
            if release is None:
                print(locale.bad_release_select[settings.lang])
                continue
            if release:
                return release

    @logger.catch
    def install_app_selected_release(self, release_data: dict, startup_support: bool) -> None:
        print(locale.installation[settings.lang])
        download_url = release_data['download_url']
        asset_size = release_data['asset_size']
        asset_sha256 = release_data['asset_sha256']
        file_path = self.download_release_file(asset_url=download_url, size=asset_size, suffix='.7z')
        print(f'{locale.release_downloaded_to[settings.lang]} -> {file_path}')
        self.install_downloaded_release(asset_path=file_path, suffix='.7z', file_git_hash=asset_sha256)
        self.delete_startup()
        if startup_support is True:
            self.add_to_registry()
        else:
            print(locale.startup_dont_support[settings.lang])
        self.configure_app()
        app_version = release_data['tag']
        self.update_release_data(app_version=app_version)
        print(locale.installation_complete[settings.lang])
        exit_input = input(locale.press_any_button[settings.lang])
        if exit_input:
            sys.exit(1)

    @staticmethod
    def __show_app_latest_release(release_data: ReleaseSchemas) -> dict | None:
        print(locale.latest_release[settings.lang])
        html_url = release_data.html_url
        author = release_data.author.login
        tag = release_data.tag_name
        download_url = release_data.assets[0].browser_download_url
        description = release_data.body
        create_date = release_data.created_at
        asset_size = release_data.assets[0].size
        asset_mb_size = calculate_upload_size(size=asset_size)
        asset_sha256 = release_data.assets[0].digest.replace('sha256:', '')
        create_date_formated = f'{create_date.date()} {create_date.time()}({create_date.tzinfo})'
        print(f'{locale.release_data[settings.lang]['tag']} -> {tag}')
        print(f'{locale.release_data[settings.lang]['author']} -> {author}')
        print(f'{locale.release_data[settings.lang]['created']} -> {create_date_formated}')
        print(f'{locale.release_data[settings.lang]['size']} -> {asset_mb_size:.2f} MB')
        print(f'{locale.release_data[settings.lang]['release_url']} -> {html_url}')
        print(f'{locale.release_data[settings.lang]['description']} -> \n{description}')
        print('----------------------')
        actions = {'y', 'n'}
        while True:
            download = input(f'{locale.install[settings.lang]} (y/n): ').lower()
            if download in actions:
                if download == 'y':
                    release_data = {
                        'tag': tag,
                        'author': author,
                        'create_date': create_date.isoformat(),
                        'download_url': download_url,
                        'asset_size': asset_size,
                        'asset_sha256': asset_sha256,
                    }
                    return release_data
                else:
                    exit(0)
            else:
                print(f'{locale.chose_wrong_parameter[settings.lang]} -> {download}')
                continue
