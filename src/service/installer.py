import hashlib
import os
import shutil
import sys
import webbrowser

import py7zr
from loguru import logger

from src.const import Translation as locale
from src.settings import settings


class Installer:

    @logger.catch
    def get_asset_sha256(self, asset_path: str) -> str:
        print(locale.calculate_hash[settings.lang])
        sha256_hash = hashlib.sha256()
        with open(asset_path, "rb") as f:
            for byte_block in iter(lambda: f.read(4096), b""):
                sha256_hash.update(byte_block)
            hash_256 = sha256_hash.hexdigest()
            return hash_256

    @logger.catch
    def extract_assets(self, assets_path: str):
        extract_path = os.getcwd()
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
    def install_downloaded_release(self, asset_path: str, suffix: str, file_git_hash: str) -> None:
        print(locale.copy_release[settings.lang])
        current_path = os.getcwd()
        dest_path = rf'{current_path}{suffix}'
        shutil.copy2(asset_path, dest_path)
        print(f"{locale.file_name[settings.lang]} -> '{asset_path}'"
              f" {locale.copied_to[settings.lang]} -> '{dest_path}'.")
        asset_256 = self.get_asset_sha256(asset_path=dest_path)
        if asset_256 == file_git_hash:
            print(locale.hash_success[settings.lang])
            self.extract_assets(assets_path=dest_path)
        else:
            print({locale.hash_mismatch[settings.lang]})
            print(f'{locale.archive_hash[settings.lang]} -> {asset_256}')
            print(f'{locale.git_hash[settings.lang]} -> {file_git_hash}')
            os.remove(dest_path)
            sys.exit(1)

    @logger.catch
    def copy_app_manifest(self, asset_path: str, suffix: str) -> None:
        print(locale.copy_manifest[settings.lang])
        current_path = os.getcwd()
        dest_path = os.path.join(current_path,  f'release_manifest_latest{suffix}')
        shutil.copy(asset_path, dest_path)
        print(f"{locale.manifest[settings.lang]} -> '{asset_path}'"
              f" {locale.copied_to[settings.lang]} -> '{dest_path}'.")
