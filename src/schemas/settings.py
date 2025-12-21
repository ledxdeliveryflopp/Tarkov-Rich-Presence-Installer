from typing import Literal

from pydantic import BaseModel


class CoreSettings(BaseModel):
    profiler: bool
    log_folder_path: str
    deque_search: bool
    deque_max_depth: int


class PresenceSettings(BaseModel):
    refresh_time: int
    timer_mode: Literal['divided', 'general']
    show_zero_prestige: bool


class RootSettings(BaseModel):
    language: str
    presence: PresenceSettings


class AppSettings(BaseModel):
    settings: RootSettings
