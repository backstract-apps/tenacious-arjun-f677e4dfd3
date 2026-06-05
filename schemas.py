from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class DailyLogs(BaseModel):
    user_id: int
    log_date: str
    total_steps: int
    total_water_ml: int
    step_goal_met: int
    water_goal_met: int
    streak_day_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadDailyLogs(BaseModel):
    user_id: int
    log_date: str
    total_steps: int
    total_water_ml: int
    step_goal_met: int
    water_goal_met: int
    streak_day_count: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    daily_log_id: int
    entry_type: str
    value: int
    logged_at_dt: Any


class ReadLogEntries(BaseModel):
    daily_log_id: int
    entry_type: str
    value: int
    logged_at_dt: Any
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    display_name: str
    weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    preferred_unit_water: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: int
    display_name: str
    weight_kg: Optional[float]=None
    activity_level: Optional[str]=None
    preferred_unit_water: Optional[str]=None
    class Config:
        from_attributes = True


class UserGoals(BaseModel):
    user_id: int
    daily_step_target: int
    daily_water_target_ml: int
    updated_at_dt: Optional[Any]=None


class ReadUserGoals(BaseModel):
    user_id: int
    daily_step_target: int
    daily_water_target_ml: int
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostDailyLogs(BaseModel):
    user_id: int = Field(...)
    log_date: str = Field(..., max_length=100)
    total_steps: int = Field(...)
    total_water_ml: int = Field(...)
    step_goal_met: int = Field(...)
    water_goal_met: int = Field(...)
    streak_day_count: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutDailyLogsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    log_date: str = Field(..., max_length=100)
    total_steps: int = Field(...)
    total_water_ml: int = Field(...)
    step_goal_met: int = Field(...)
    water_goal_met: int = Field(...)
    streak_day_count: int = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=100)
    weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    preferred_unit_water: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    display_name: str = Field(..., max_length=100)
    weight_kg: Optional[Any]=None
    activity_level: Optional[str]=None
    preferred_unit_water: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserGoals(BaseModel):
    user_id: Union[int, float] = Field(...)
    daily_step_target: Union[int, float] = Field(...)
    daily_water_target_ml: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserGoalsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    daily_step_target: Union[int, float] = Field(...)
    daily_water_target_ml: Union[int, float] = Field(...)
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    daily_log_id: Union[int, float] = Field(...)
    entry_type: str = Field(..., max_length=20)
    value: Union[int, float] = Field(...)
    logged_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: str = Field(..., max_length=100)
    daily_log_id: Union[int, float] = Field(...)
    entry_type: str = Field(..., max_length=20)
    value: Union[int, float] = Field(...)
    logged_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserGoalsIdQueryParams(BaseModel):
    """Query parameter validation for get_user_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserGoalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_goals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
