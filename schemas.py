from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Subscribers(BaseModel):
    email: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    signup_source: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSubscribers(BaseModel):
    email: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    signup_source: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AdminUsers(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    last_login_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadAdminUsers(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    last_login_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class AnalyticsSnapshots(BaseModel):
    metric_name: Optional[str]=None
    metric_value: Optional[str]=None
    snapshot_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadAnalyticsSnapshots(BaseModel):
    metric_name: Optional[str]=None
    metric_value: Optional[str]=None
    snapshot_time_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostAdminUsers(BaseModel):
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    last_login_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscribers(BaseModel):
    email: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    signup_source: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAnalyticsSnapshots(BaseModel):
    metric_name: Optional[str]=None
    metric_value: Optional[str]=None
    snapshot_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAdminUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    hashed_password: Optional[str]=None
    role: Optional[str]=None
    last_login_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAnalyticsSnapshotsId(BaseModel):
    id: int = Field(...)
    metric_name: Optional[str]=None
    metric_value: Optional[str]=None
    snapshot_time_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscribersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    signup_source: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAnalyticsSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for get_analytics_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for get_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscribersIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscribers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAdminUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_admin_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAnalyticsSnapshotsIdQueryParams(BaseModel):
    """Query parameter validation for delete_analytics_snapshots_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
