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
        return datetime.now()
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


async def get_reports_id(db: Session, id: int):

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))

    reports_one = query.first()

    reports_one = (
        (
            reports_one.to_dict()
            if hasattr(reports_one, "to_dict")
            else vars(reports_one)
        )
        if reports_one
        else reports_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_one": reports_one},
    }
    return res


async def post_reports(db: Session, raw_data: schemas.PostReports):
    user_id: int = raw_data.user_id
    template_id: int = raw_data.template_id
    input_prompt: str = raw_data.input_prompt
    final_report_text: str = raw_data.final_report_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "template_id": template_id,
        "input_prompt": input_prompt,
        "created_at_dt": created_at_dt,
        "final_report_text": final_report_text,
    }
    new_reports = models.Reports(**record_to_be_added)
    db.add(new_reports)
    db.commit()
    # db.refresh(new_reports)
    reports_inserted_record = new_reports.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_inserted_record": reports_inserted_record},
    }
    return res


async def put_reports_id(db: Session, raw_data: schemas.PutReportsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    template_id: int = raw_data.template_id
    input_prompt: str = raw_data.input_prompt
    final_report_text: str = raw_data.final_report_text
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))
    reports_edited_record = query.first()

    if reports_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "template_id": template_id,
            "input_prompt": input_prompt,
            "created_at_dt": created_at_dt,
            "final_report_text": final_report_text,
        }.items():
            setattr(reports_edited_record, key, value)

        db.commit()

        # db.refresh(reports_edited_record)

        reports_edited_record = (
            reports_edited_record.to_dict()
            if hasattr(reports_edited_record, "to_dict")
            else vars(reports_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_edited_record": reports_edited_record},
    }
    return res


async def delete_reports_id(db: Session, id: int):

    query = db.query(models.Reports)
    query = query.filter(and_(models.Reports.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reports_deleted = record_to_delete.to_dict()
    else:
        reports_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_deleted": reports_deleted},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    google_id: str = raw_data.google_id
    email: str = raw_data.email
    api_key_encrypted: str = raw_data.api_key_encrypted
    settings_json: str = raw_data.settings_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "google_id": google_id,
        "created_at_dt": created_at_dt,
        "settings_json": settings_json,
        "api_key_encrypted": api_key_encrypted,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_reports(db: Session):

    query = db.query(models.Reports)

    reports_all = query.all()
    reports_all = (
        [new_data.to_dict() for new_data in reports_all] if reports_all else reports_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reports_all": reports_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_templates(db: Session):

    query = db.query(models.Templates)

    templates_all = query.all()
    templates_all = (
        [new_data.to_dict() for new_data in templates_all]
        if templates_all
        else templates_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_all": templates_all},
    }
    return res


async def post_templates(db: Session, raw_data: schemas.PostTemplates):
    user_id: int = raw_data.user_id
    template_name: str = raw_data.template_name
    structure_json: str = raw_data.structure_json
    is_default: int = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "is_default": is_default,
        "created_at_dt": created_at_dt,
        "template_name": template_name,
        "structure_json": structure_json,
    }
    new_templates = models.Templates(**record_to_be_added)
    db.add(new_templates)
    db.commit()
    # db.refresh(new_templates)
    templates_inserted_record = new_templates.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_inserted_record": templates_inserted_record},
    }
    return res


async def delete_templates_id(db: Session, id: int):

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        templates_deleted = record_to_delete.to_dict()
    else:
        templates_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_deleted": templates_deleted},
    }
    return res


async def get_templates_id(db: Session, id: int):

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))

    templates_one = query.first()

    templates_one = (
        (
            templates_one.to_dict()
            if hasattr(templates_one, "to_dict")
            else vars(templates_one)
        )
        if templates_one
        else templates_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_one": templates_one},
    }
    return res


async def put_templates_id(db: Session, raw_data: schemas.PutTemplatesId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    template_name: str = raw_data.template_name
    structure_json: str = raw_data.structure_json
    is_default: int = raw_data.is_default
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Templates)
    query = query.filter(and_(models.Templates.id == id))
    templates_edited_record = query.first()

    if templates_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "is_default": is_default,
            "created_at_dt": created_at_dt,
            "template_name": template_name,
            "structure_json": structure_json,
        }.items():
            setattr(templates_edited_record, key, value)

        db.commit()

        # db.refresh(templates_edited_record)

        templates_edited_record = (
            templates_edited_record.to_dict()
            if hasattr(templates_edited_record, "to_dict")
            else vars(templates_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"templates_edited_record": templates_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    google_id: str = raw_data.google_id
    email: str = raw_data.email
    api_key_encrypted: str = raw_data.api_key_encrypted
    settings_json: str = raw_data.settings_json
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "google_id": google_id,
            "created_at_dt": created_at_dt,
            "settings_json": settings_json,
            "api_key_encrypted": api_key_encrypted,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res
