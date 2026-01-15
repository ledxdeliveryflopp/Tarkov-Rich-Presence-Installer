import hashlib
import json
import os
import shutil
import sys
from typing import Optional

import py7zr
from loguru import logger

from src.const import Translation as locale
from src.schemas.repos import ReleasesList, ReleaseSchemas
from src.service.api import GitHubApi
from src.service.configurator import AppConfigurator
from src.service.registry import WinRegistryService
from src.settings import settings
from src.utils import get_sha256, clear_console


class Installer(GitHubApi, WinRegistryService, AppConfigurator):

    def __init__(self):
        super().__init__()

    @logger.catch
    @clear_console
    def get_asset_sha256(self, asset_path: str) -> str:
        print(locale.calculate_hash[settings.lang])
        sha256_hash = hashlib.sha256()
        with open(asset_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
            hash_256 = sha256_hash.hexdigest()
            return hash_256

    @logger.catch
    @clear_console
    def extract_assets(self, assets_path: str, install_dir: Optional[str] = None):
        if install_dir:
            extract_path = install_dir
        else:
            extract_path = os.getcwd()
        logger.info(f'extracting {assets_path} to -> {extract_path}')
        print(f'{locale.app_unpack[settings.lang]} -> {extract_path}')
        try:
            with py7zr.SevenZipFile(assets_path, mode='r') as archive:
                archive.extractall(path=extract_path)
            print(f'{locale.success_unpack[settings.lang]} -> {extract_path}')
            os.remove(assets_path)
        except py7zr.Bad7zFile as e:
            logger.error(e)
            print(locale.bad_archive[settings.lang])
        except Exception as e:
            logger.error(e)
            print(locale.unexpected_err[settings.lang])

    @logger.catch
    @clear_console
    def install_downloaded_release(
            self, asset_path: str, suffix: str, file_git_hash: str, install_dir: Optional[str] = None,
    ) -> None:
        print(locale.copy_release[settings.lang])
        if install_dir:
            dest_path = rf'{install_dir}dist{suffix}'
        else:
            current_path = os.getcwd()
            dest_path = rf'{current_path}{suffix}'
        logger.info(f'copying {asset_path} -> {dest_path}')
        shutil.copy2(asset_path, dest_path)
        print(f"{locale.file_name[settings.lang]} -> '{asset_path}'"
              f" {locale.copied_to[settings.lang]} -> '{dest_path}'.")
        asset_256 = self.get_asset_sha256(asset_path=dest_path)
        logger.info(f'asset hash -> {asset_256}')
        logger.info(f'git asset hash -> {file_git_hash}')
        if asset_256 == file_git_hash:
            print(locale.hash_success[settings.lang])
            self.extract_assets(assets_path=dest_path)
        else:
            logger.warning(f'hash mismatch, git -> {file_git_hash}, get hash -> {asset_256}')
            print({locale.hash_mismatch[settings.lang]})
            print(f'{locale.archive_hash[settings.lang]} -> {asset_256}')
            print(f'{locale.git_hash[settings.lang]} -> {file_git_hash}')
            os.remove(dest_path)
            sys.exit(1)

    @logger.catch
    @clear_console
    def copy_app_manifest(self, manifest_path: str, suffix: str) -> None:
        print(locale.copy_manifest[settings.lang])
        current_path = os.getcwd()
        dest_path = os.path.join(current_path,  f'release_manifest_latest{suffix}')
        logger.info(f'copying manifest -> {manifest_path}{suffix} -> {dest_path}')
        shutil.copy(manifest_path, dest_path)
        print(f"{locale.manifest[settings.lang]} -> '{manifest_path}'"
              f" {locale.copied_to[settings.lang]} -> '{dest_path}'.")

    @staticmethod
    @clear_console
    def get_manifest_data(manifest_path: str) -> dict | None:
        logger.info(f'Getting manifest data from -> {manifest_path}')
        try:
            with open(manifest_path, 'r') as release_manifest_file:
                data = json.load(release_manifest_file)
                logger.debug(f'Manifest data -> {data}')
                return data
        except FileNotFoundError:
            logger.warning('release_manifest_latest.json file not found')
            return None

    @staticmethod
    @clear_console
    def rename_manifest_file(install_dir: Optional[str] = None) -> None:
        print('Сохранение манифеста релиза')
        if install_dir:
            src = fr'{install_dir}\release_manifest_latest.json'
            dst = fr'{install_dir}\release_manifest.json'
        else:
            src = 'release_manifest_latest.json'
            dst = 'release_manifest.json'
        manifest_exist = os.path.exists(dst)
        if manifest_exist is True:
            logger.debug('remove old manifest file')
            os.remove(dst)
        os.rename(src, dst)

    @logger.catch
    @clear_console
    def install_selected_release(
            self, release_data: ReleaseSchemas, startup_support: bool, install_dir: Optional[str] = None
    ) -> None:
        logger.debug(f'release data -> {release_data.model_dump()}')
        asset_data = None
        for asset in release_data.assets:
            if asset.name == 'dist.7z':
                asset_data = asset
                logger.info(f'release asset data -> {asset_data}')
        if not asset_data:
            logger.error('release asset data empty')
            print('Empty asset data')
            return None
        asset_size = asset_data.size
        asset_sha256 = get_sha256(sha_hash=asset_data.digest)
        download_url = asset_data.browser_download_url
        file_path = self.download_file(asset_url=download_url, size=asset_size, suffix='.7z')
        print(f'{locale.release_downloaded_to[settings.lang]} -> {file_path}')
        self.install_downloaded_release(
            asset_path=file_path, suffix='.7z', file_git_hash=asset_sha256, install_dir=install_dir,
        )
        self.delete_startup()
        if startup_support is True:
            self.add_to_registry()
        else:
            print(locale.startup_dont_support[settings.lang])
        self.configure_app()
        self.rename_manifest_file()
        print(locale.installation_complete[settings.lang])
        exit_input = input(locale.press_any_button[settings.lang])
        if exit_input:
            sys.exit(1)
