from typing import Literal

from pydantic import BaseModel


class CoreSettings(BaseModel):
    profiler: bool
    log_folder_path: str
    deque_search: bool
    deque_max_depth: int


class PresenceSettings(BaseModel):
    refresh_time: int
    timer_mode: str
    show_zero_prestige: Literal['divided', 'general']


class RootSettings(BaseModel):
    language: str
    presence: PresenceSettings


class AppSettings(BaseModel):
    settings: RootSettings
