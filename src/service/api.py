import tempfile
import time

import httpx
from loguru import logger
from tqdm import tqdm

from src.const import GitHub
from src.schemas.repos import ReleasesList, ReleaseSchemas
from src.service.installer import Installer
from src.const import Translation as locale
from src.settings import settings


class GitHubApi(Installer):

    def __init__(self):
        super().__init__()
        self.releases_list = f'{GitHub.GITHUB_API}{GitHub.GITHUB_OWNER}/{GitHub.GITHUB_REPO}/releases'
        self.latest_release = f'{GitHub.GITHUB_API}{GitHub.GITHUB_OWNER}/{GitHub.GITHUB_REPO}/releases/latest'
        self.token = 'Bearer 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' # noqa

    @logger.catch(reraise=True)
    def get_releases_list(self) -> ReleasesList:
        response = httpx.get(url=self.releases_list)
        validated = ReleasesList(response.json())
        return validated

    @logger.catch(reraise=True)
    def get_latest_release(self) -> ReleaseSchemas:
        print(locale.get_latest_release[settings.lang])
        headers = {'Authorization': self.token}
        response = httpx.get(
            url=self.latest_release, headers=headers,
        )
        validated = ReleaseSchemas(**response.json())
        return validated

    @logger.catch(reraise=True)
    def get_installer_version_release(self, version: str) -> ReleaseSchemas:
        headers = {'Authorization': self.token}
        url = f'{GitHub.GITHUB_API}{GitHub.GITHUB_OWNER}/{GitHub.GITHUB_INSTALLER_REPO}/releases/tags/{version}'
        response = httpx.get(url=url, headers=headers)
        validated = ReleaseSchemas(**response.json())
        return validated

    @logger.catch(reraise=True)
    def download_release_file(self, asset_url: str, size: int | float, suffix: str) -> str:
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as download_file:
            headers = {'Accept': 'application/octet-stream', 'Authorization': self.token}
            find_response = httpx.get(url=asset_url, headers=headers)
            if find_response.status_code != 200:
                new_location = find_response.headers['Location']
                new_location_weight = httpx.get(url=new_location, headers=headers)
                new_size = int(new_location_weight.headers['Content-Length'])
            else:
                new_location = asset_url
                new_size = size
            with httpx.stream(method='GET', url=new_location, headers=headers) as response:
                with tqdm(total=new_size, unit_scale=True, unit_divisor=1024, unit="B", colour='blue') as progress:
                    num_bytes_downloaded = response.num_bytes_downloaded
                    for chunk in response.iter_bytes():
                        download_file.write(chunk)
                        progress.update(response.num_bytes_downloaded - num_bytes_downloaded)
                        num_bytes_downloaded = response.num_bytes_downloaded
            time.sleep(4)
            return download_file.name
