from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    google_id: Optional[str]=None
    email: Optional[str]=None
    api_key_encrypted: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    google_id: Optional[str]=None
    email: Optional[str]=None
    api_key_encrypted: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Templates(BaseModel):
    user_id: Optional[int]=None
    template_name: Optional[str]=None
    structure_json: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadTemplates(BaseModel):
    user_id: Optional[int]=None
    template_name: Optional[str]=None
    structure_json: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reports(BaseModel):
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    input_prompt: Optional[str]=None
    final_report_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReports(BaseModel):
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    input_prompt: Optional[str]=None
    final_report_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostReports(BaseModel):
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    input_prompt: Optional[str]=None
    final_report_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReportsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    template_id: Optional[int]=None
    input_prompt: Optional[str]=None
    final_report_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    google_id: Optional[str]=None
    email: Optional[str]=None
    api_key_encrypted: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTemplates(BaseModel):
    user_id: Optional[int]=None
    template_name: Optional[str]=None
    structure_json: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTemplatesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    template_name: Optional[str]=None
    structure_json: Optional[str]=None
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    google_id: Optional[str]=None
    email: Optional[str]=None
    api_key_encrypted: Optional[str]=None
    settings_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetReportsIdQueryParams(BaseModel):
    """Query parameter validation for get_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReportsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reports_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for delete_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTemplatesIdQueryParams(BaseModel):
    """Query parameter validation for get_templates_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
