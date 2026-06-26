from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Appointments(BaseModel):
    citizen_id: Optional[Union[int, float]]=None
    office_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    counter_id: Optional[Union[int, float]]=None
    token_number: Optional[str]=None
    booking_date_dt: Optional[Any]=None
    slot_time_dt: Optional[Any]=None
    status: Optional[str]=None
    queue_position: Optional[Union[int, float]]=None
    qr_code_url: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadAppointments(BaseModel):
    citizen_id: Optional[Union[int, float]]=None
    office_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    counter_id: Optional[Union[int, float]]=None
    token_number: Optional[str]=None
    booking_date_dt: Optional[Any]=None
    slot_time_dt: Optional[Any]=None
    status: Optional[str]=None
    queue_position: Optional[Union[int, float]]=None
    qr_code_url: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Counters(BaseModel):
    office_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCounters(BaseModel):
    office_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    notification_type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: Optional[Union[int, float]]=None
    notification_type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[Union[int, float]]=None
    sent_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Offices(BaseModel):
    name: str
    organization_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    operating_hours: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadOffices(BaseModel):
    name: str
    organization_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    latitude: Optional[float]=None
    longitude: Optional[float]=None
    operating_hours: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Services(BaseModel):
    office_id: Optional[Union[int, float]]=None
    name: str
    description: Optional[str]=None
    average_duration_minutes: Optional[Union[int, float]]=None
    daily_slot_capacity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    token_prefix: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadServices(BaseModel):
    office_id: Optional[Union[int, float]]=None
    name: str
    description: Optional[str]=None
    average_duration_minutes: Optional[Union[int, float]]=None
    daily_slot_capacity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    token_prefix: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    office_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    office_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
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



class PostNotifications(BaseModel):
    user_id: Optional[int]=None
    notification_type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[int]=None
    notification_type: Optional[str]=None
    message: Optional[str]=None
    is_read: Optional[int]=None
    sent_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCounters(BaseModel):
    office_id: Optional[int]=None
    service_id: Optional[int]=None
    name: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCountersId(BaseModel):
    id: str = Field(..., max_length=100)
    office_id: Optional[int]=None
    service_id: Optional[int]=None
    name: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOffices(BaseModel):
    name: str = Field(..., max_length=255)
    organization_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    operating_hours: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOfficesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    organization_type: Optional[str]=None
    address: Optional[str]=None
    city: Optional[str]=None
    latitude: Optional[Any]=None
    longitude: Optional[Any]=None
    operating_hours: Optional[str]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppointments(BaseModel):
    citizen_id: Optional[Union[int, float]]=None
    office_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    counter_id: Optional[Union[int, float]]=None
    token_number: Optional[str]=None
    booking_date_dt: Optional[str]=None
    slot_time_dt: Optional[str]=None
    status: Optional[str]=None
    queue_position: Optional[Union[int, float]]=None
    qr_code_url: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppointmentsId(BaseModel):
    id: str = Field(..., max_length=100)
    citizen_id: Optional[Union[int, float]]=None
    office_id: Optional[Union[int, float]]=None
    service_id: Optional[Union[int, float]]=None
    counter_id: Optional[Union[int, float]]=None
    token_number: Optional[str]=None
    booking_date_dt: Optional[str]=None
    slot_time_dt: Optional[str]=None
    status: Optional[str]=None
    queue_position: Optional[Union[int, float]]=None
    qr_code_url: Optional[str]=None
    notes: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostServices(BaseModel):
    office_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    average_duration_minutes: Optional[Union[int, float]]=None
    daily_slot_capacity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    token_prefix: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutServicesId(BaseModel):
    id: str = Field(..., max_length=100)
    office_id: Optional[Union[int, float]]=None
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    average_duration_minutes: Optional[Union[int, float]]=None
    daily_slot_capacity: Optional[Union[int, float]]=None
    is_active: Optional[Union[int, float]]=None
    token_prefix: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    office_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    role: Optional[str]=None
    office_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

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


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCountersIdQueryParams(BaseModel):
    """Query parameter validation for get_counters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCountersIdQueryParams(BaseModel):
    """Query parameter validation for delete_counters_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOfficesIdQueryParams(BaseModel):
    """Query parameter validation for get_offices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOfficesIdQueryParams(BaseModel):
    """Query parameter validation for delete_offices_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for get_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetServicesIdQueryParams(BaseModel):
    """Query parameter validation for get_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppointmentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_appointments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteServicesIdQueryParams(BaseModel):
    """Query parameter validation for delete_services_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
