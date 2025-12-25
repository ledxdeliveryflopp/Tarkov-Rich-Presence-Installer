from pydantic import BaseModel, Field


class CoreSettings(BaseModel):
    profiler: bool
    log_folder_path: str
    deque_search: bool
    deque_max_depth: int


class PresenceSettings(BaseModel):
    refresh_time: int = Field(gt=1)
    show_zero_prestige: bool


class RootSettings(BaseModel):
    language: str
    presence: PresenceSettings


class AppSettings(BaseModel):
    settings: RootSettings
