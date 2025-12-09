from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_admin_users(db: Session):

    query = db.query(models.AdminUsers)

    admin_users_all = query.all()
    admin_users_all = (
        [new_data.to_dict() for new_data in admin_users_all]
        if admin_users_all
        else admin_users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_all": admin_users_all},
    }
    return res


async def get_subscribers(db: Session):

    query = db.query(models.Subscribers)

    subscribers_all = query.all()
    subscribers_all = (
        [new_data.to_dict() for new_data in subscribers_all]
        if subscribers_all
        else subscribers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_all": subscribers_all},
    }
    return res


async def get_analytics_snapshots(db: Session):

    query = db.query(models.AnalyticsSnapshots)

    analytics_snapshots_all = query.all()
    analytics_snapshots_all = (
        [new_data.to_dict() for new_data in analytics_snapshots_all]
        if analytics_snapshots_all
        else analytics_snapshots_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_snapshots_all": analytics_snapshots_all},
    }
    return res


async def get_analytics_snapshots_id(db: Session, id: int):

    query = db.query(models.AnalyticsSnapshots)
    query = query.filter(and_(models.AnalyticsSnapshots.id == id))

    analytics_snapshots_one = query.first()

    analytics_snapshots_one = (
        (
            analytics_snapshots_one.to_dict()
            if hasattr(analytics_snapshots_one, "to_dict")
            else vars(analytics_snapshots_one)
        )
        if analytics_snapshots_one
        else analytics_snapshots_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_snapshots_one": analytics_snapshots_one},
    }
    return res


async def get_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    admin_users_one = query.first()

    admin_users_one = (
        (
            admin_users_one.to_dict()
            if hasattr(admin_users_one, "to_dict")
            else vars(admin_users_one)
        )
        if admin_users_one
        else admin_users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_one": admin_users_one},
    }
    return res


async def get_subscribers_id(db: Session, id: int):

    query = db.query(models.Subscribers)
    query = query.filter(and_(models.Subscribers.id == id))

    subscribers_one = query.first()

    subscribers_one = (
        (
            subscribers_one.to_dict()
            if hasattr(subscribers_one, "to_dict")
            else vars(subscribers_one)
        )
        if subscribers_one
        else subscribers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_one": subscribers_one},
    }
    return res


async def post_admin_users(db: Session, raw_data: schemas.PostAdminUsers):
    username: str = raw_data.username
    hashed_password: str = raw_data.hashed_password
    role: str = raw_data.role
    last_login_dt: str = convert_to_datetime(raw_data.last_login_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "username": username,
        "created_at_dt": created_at_dt,
        "last_login_dt": last_login_dt,
        "hashed_password": hashed_password,
    }
    new_admin_users = models.AdminUsers(**record_to_be_added)
    db.add(new_admin_users)
    db.commit()
    db.refresh(new_admin_users)
    admin_users_inserted_record = new_admin_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_inserted_record": admin_users_inserted_record},
    }
    return res


async def post_subscribers(db: Session, raw_data: schemas.PostSubscribers):
    email: str = raw_data.email
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    signup_source: str = raw_data.signup_source
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "last_name": last_name,
        "first_name": first_name,
        "created_at_dt": created_at_dt,
        "signup_source": signup_source,
    }
    new_subscribers = models.Subscribers(**record_to_be_added)
    db.add(new_subscribers)
    db.commit()
    db.refresh(new_subscribers)
    subscribers_inserted_record = new_subscribers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_inserted_record": subscribers_inserted_record},
    }
    return res


async def post_analytics_snapshots(
    db: Session, raw_data: schemas.PostAnalyticsSnapshots
):
    metric_name: str = raw_data.metric_name
    metric_value: str = raw_data.metric_value
    snapshot_time_dt: str = convert_to_datetime(raw_data.snapshot_time_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "metric_name": metric_name,
        "metric_value": metric_value,
        "created_at_dt": created_at_dt,
        "snapshot_time_dt": snapshot_time_dt,
    }
    new_analytics_snapshots = models.AnalyticsSnapshots(**record_to_be_added)
    db.add(new_analytics_snapshots)
    db.commit()
    db.refresh(new_analytics_snapshots)
    analytics_snapshots_inserted_record = new_analytics_snapshots.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "analytics_snapshots_inserted_record": analytics_snapshots_inserted_record
        },
    }
    return res


async def put_admin_users_id(db: Session, raw_data: schemas.PutAdminUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    hashed_password: str = raw_data.hashed_password
    role: str = raw_data.role
    last_login_dt: str = convert_to_datetime(raw_data.last_login_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))
    admin_users_edited_record = query.first()

    if admin_users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "username": username,
            "created_at_dt": created_at_dt,
            "last_login_dt": last_login_dt,
            "hashed_password": hashed_password,
        }.items():
            setattr(admin_users_edited_record, key, value)

        db.commit()
        db.refresh(admin_users_edited_record)

        admin_users_edited_record = (
            admin_users_edited_record.to_dict()
            if hasattr(admin_users_edited_record, "to_dict")
            else vars(admin_users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_edited_record": admin_users_edited_record},
    }
    return res


async def put_analytics_snapshots_id(
    db: Session, raw_data: schemas.PutAnalyticsSnapshotsId
):
    id: int = raw_data.id
    metric_name: str = raw_data.metric_name
    metric_value: str = raw_data.metric_value
    snapshot_time_dt: str = convert_to_datetime(raw_data.snapshot_time_dt)
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.AnalyticsSnapshots)
    query = query.filter(and_(models.AnalyticsSnapshots.id == id))
    analytics_snapshots_edited_record = query.first()

    if analytics_snapshots_edited_record:
        for key, value in {
            "id": id,
            "metric_name": metric_name,
            "metric_value": metric_value,
            "created_at_dt": created_at_dt,
            "snapshot_time_dt": snapshot_time_dt,
        }.items():
            setattr(analytics_snapshots_edited_record, key, value)

        db.commit()
        db.refresh(analytics_snapshots_edited_record)

        analytics_snapshots_edited_record = (
            analytics_snapshots_edited_record.to_dict()
            if hasattr(analytics_snapshots_edited_record, "to_dict")
            else vars(analytics_snapshots_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "analytics_snapshots_edited_record": analytics_snapshots_edited_record
        },
    }
    return res


async def put_subscribers_id(db: Session, raw_data: schemas.PutSubscribersId):
    id: int = raw_data.id
    email: str = raw_data.email
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    signup_source: str = raw_data.signup_source
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Subscribers)
    query = query.filter(and_(models.Subscribers.id == id))
    subscribers_edited_record = query.first()

    if subscribers_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "last_name": last_name,
            "first_name": first_name,
            "created_at_dt": created_at_dt,
            "signup_source": signup_source,
        }.items():
            setattr(subscribers_edited_record, key, value)

        db.commit()
        db.refresh(subscribers_edited_record)

        subscribers_edited_record = (
            subscribers_edited_record.to_dict()
            if hasattr(subscribers_edited_record, "to_dict")
            else vars(subscribers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_edited_record": subscribers_edited_record},
    }
    return res


async def delete_subscribers_id(db: Session, id: int):

    query = db.query(models.Subscribers)
    query = query.filter(and_(models.Subscribers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        subscribers_deleted = record_to_delete.to_dict()
    else:
        subscribers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"subscribers_deleted": subscribers_deleted},
    }
    return res


async def delete_admin_users_id(db: Session, id: int):

    query = db.query(models.AdminUsers)
    query = query.filter(and_(models.AdminUsers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        admin_users_deleted = record_to_delete.to_dict()
    else:
        admin_users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"admin_users_deleted": admin_users_deleted},
    }
    return res


async def delete_analytics_snapshots_id(db: Session, id: int):

    query = db.query(models.AnalyticsSnapshots)
    query = query.filter(and_(models.AnalyticsSnapshots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        analytics_snapshots_deleted = record_to_delete.to_dict()
    else:
        analytics_snapshots_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"analytics_snapshots_deleted": analytics_snapshots_deleted},
    }
    return res
