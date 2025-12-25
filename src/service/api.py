import os
import tempfile
import time
from typing import Optional

import httpcore
import httpx
from loguru import logger
from tqdm import tqdm

from src.const import GitHub
from src.schemas.repos import ReleasesList, ReleaseSchemas
from src.const import Translation as locale
from src.settings import settings


class GitHubApi:

    def __init__(self):
        self.releases_list = f'{GitHub.GITHUB_API}{GitHub.GITHUB_OWNER}/{GitHub.GITHUB_REPO}/releases'
        self.latest_release = f'{GitHub.GITHUB_API}{GitHub.GITHUB_OWNER}/{GitHub.GITHUB_REPO}/releases/latest'

    def get_releases_list(self) -> ReleasesList:
        try:
            response = httpx.get(url=self.releases_list, timeout=120)
            validated = ReleasesList(response.json())
            return validated
        except (httpx.ConnectTimeout, httpcore.ConnectTimeout) as exc:
            print('Ошибка подключения к GitHub, повторяем попытку...')
            logger.error(exc)
            return self.get_releases_list()

    def get_latest_release(self) -> ReleaseSchemas:
        print(locale.get_latest_release[settings.lang])
        try:
            response = httpx.get(url=self.latest_release, timeout=120)
            validated = ReleaseSchemas(**response.json())
            return validated
        except (httpx.ConnectTimeout, httpcore.ConnectTimeout) as exc:
            print('Ошибка подключения к GitHub, повторяем попытку...')
            logger.error(exc)
            return self.get_latest_release()

    def get_installer_version_release(self, version: str) -> ReleaseSchemas:
        url = f'{GitHub.GITHUB_API}{GitHub.GITHUB_OWNER}/{GitHub.GITHUB_INSTALLER_REPO}/releases/tags/{version}'
        try:
            response = httpx.get(url=url, timeout=120)
            validated = ReleaseSchemas(**response.json())
            return validated
        except (httpx.ConnectTimeout, httpcore.ConnectTimeout) as exc:
            print('Ошибка подключения к GitHub, повторяем попытку...')
            logger.error(exc)
            return self.get_installer_version_release(version=version)

    @logger.catch
    def download_file(self, asset_url: str, size: Optional[int | float], suffix: str) -> str:
        logger.info(f'Downloading -> {asset_url} with size -> {size} and suffix -> {suffix}')
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as download_file:
            headers = {'Accept': 'application/octet-stream'}
            timeout = 50000
            find_response = httpx.get(url=asset_url, headers=headers, timeout=timeout)
            if find_response.status_code == 201 or find_response.status_code == 302:
                logger.info(f'find response -> {find_response.status_code} -> {find_response.text}')
                new_location = find_response.headers['Location']
                logger.info(f'new download path -> {new_location}')
                new_location_weight = httpx.get(url=new_location, headers=headers)
                new_size = int(new_location_weight.headers['Content-Length'])
            else:
                logger.warning(
                    f'find response -> {find_response.status_code} -> {find_response.text}, timeout -> {timeout}',
                )
                print('Ошибка при скачивании файла, повторяем...')
                time.sleep(5)
                self.download_file(asset_url, size, suffix)
            with httpx.stream(method='GET', url=new_location, headers=headers, timeout=120) as response:
                with tqdm(total=new_size, unit_scale=True, unit_divisor=1024, unit="B", colour='blue') as progress:
                    num_bytes_downloaded = response.num_bytes_downloaded
                    for chunk in response.iter_bytes():
                        download_file.write(chunk)
                        progress.update(response.num_bytes_downloaded - num_bytes_downloaded)
                        num_bytes_downloaded = response.num_bytes_downloaded
            time.sleep(1)
            os.system('cls')
            return download_file.name
