import os
import shutil
from typing import Optional

from loguru import logger

from src.schemas.repos import ReleasesList, ReleaseAssetSchemas, ReleaseSchemas
from src.service.api import GitHubApi
from src.const import Translation as locale
from src.settings import settings
from src.utils import calculate_upload_size, clear_console


class ReleasesService(GitHubApi):

    @logger.catch
    def __get_app_release_list(self, releases_list: ReleasesList) -> (ReleasesList, int):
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
            asset_size = release_data.assets[0].size
            asset_mb_size = calculate_upload_size(size=asset_size)
            create_date_formated = f'{create_date.date()} {create_date.time()}({create_date.tzinfo})'
            print(f'{release_count}: {locale.release_data[settings.lang]['tag']} -> {tag}')
            print(f'{release_count}: {locale.release_data[settings.lang]['author']} -> {author}')
            print(f'{release_count}: {locale.release_data[settings.lang]['created']} -> {create_date_formated}')
            print(f'{locale.release_data[settings.lang]['size']} -> {asset_mb_size:.2f} MB')
            print(f'{release_count}: {locale.release_data[settings.lang]['release_url']} -> {html_url}')
            print(f'{release_count}: {locale.release_data[settings.lang]['description']} -> \n{description}')
            print('##########################')
            info[release_count] = release_data
            release_count += 1
        print(locale.end_release_list[settings.lang])
        return info, release_count - 1

    @staticmethod
    @clear_console
    def show_latest_release(release_data: ReleaseSchemas) -> None:
        required_actions = {'y', 'n'}
        print(locale.latest_release[settings.lang])
        html_url = release_data.html_url
        author = release_data.author.login
        tag = release_data.tag_name
        description = release_data.body
        create_date = release_data.created_at
        asset_size = release_data.assets[0].size
        asset_mb_size = calculate_upload_size(size=asset_size)
        create_date_formated = f'{create_date.date()} {create_date.time()}({create_date.tzinfo})'
        print(f'{locale.release_data[settings.lang]['tag']} -> {tag}')
        print(f'{locale.release_data[settings.lang]['author']} -> {author}')
        print(f'{locale.release_data[settings.lang]['created']} -> {create_date_formated}')
        print(f'{locale.release_data[settings.lang]['size']} -> {asset_mb_size:.2f} MB')
        print(f'{locale.release_data[settings.lang]['release_url']} -> {html_url}')
        print(f'{locale.release_data[settings.lang]['description']} -> \n{description}')
        print('----------------------')
        while True:
            download = input(f'{locale.install[settings.lang]} (y/n): ').lower()
            if download in required_actions:
                if download == 'y':
                    return None
                else:
                    exit(0)
            else:
                print(f'{locale.chose_wrong_parameter[settings.lang]} -> {download}')
                continue

    @logger.catch
    @clear_console
    def select_app_release_from_list(self) -> ReleaseSchemas:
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
    @clear_console
    def copy_app_manifest_to_install_dir(self, manifest_path: str, install_dir: str, suffix: str):
        print(locale.copy_manifest[settings.lang])
        dest_path = os.path.join(install_dir,  f'release_manifest_latest{suffix}')
        logger.info(f'Copying manifest from -> {manifest_path} to -> {dest_path}')
        shutil.copy(manifest_path, dest_path)
        print(f"{locale.manifest[settings.lang]} -> '{manifest_path}'"
              f" {locale.copied_to[settings.lang]} -> '{dest_path}'.")

    @logger.catch
    @clear_console
    def copy_app_manifest(self, manifest_path: str, suffix: str) -> None:
        print(locale.copy_manifest[settings.lang])
        current_path = os.getcwd()
        dest_path = os.path.join(current_path,  f'release_manifest_latest{suffix}')
        logger.info(f'Copying manifest from -> {manifest_path} to -> {dest_path}')
        shutil.copy(manifest_path, dest_path)
        print(f"{locale.manifest[settings.lang]} -> '{manifest_path}'"
              f" {locale.copied_to[settings.lang]} -> '{dest_path}'.")

    @staticmethod
    @logger.catch
    @clear_console
    def get_release_manifest_data(release_assets: list[ReleaseAssetSchemas]) -> (str, str):
        print(locale.get_manifest_url[settings.lang])
        for data in release_assets:
            if data.name == 'release_manifest.json':
                return data.browser_download_url, data.size

    @logger.catch
    @clear_console
    def download_app_manifest(self, manifest_url: str, size: int | float, install_dir: Optional[str] = None) -> None:
        print(locale.downloading_manifest[settings.lang])
        file_path = self.download_file(asset_url=manifest_url, size=size, suffix='.json')
        if install_dir:
            self.copy_app_manifest_to_install_dir(manifest_path=file_path, install_dir=install_dir, suffix='.json')
        else:
            self.copy_app_manifest(manifest_path=file_path, suffix='.json')
