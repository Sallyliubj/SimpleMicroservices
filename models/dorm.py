from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field

class DormBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Persistent Dorm ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    name: str = Field(
        ...,
        description="Dorm name.",
        json_schema_extra={"example": "Wien Hall"},
    )
    address: str = Field(
        ...,
        description="Dorm address.",
        json_schema_extra={"example": "70 Morningside Dr, New York, NY 10027, USA"},
    )
    phone: str = Field(
        ...,
        description="Dorm phone number.",
        json_schema_extra={"example": "+12125551234"},
    )
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "name": "Wien Hall",
                    "address": "70 Morningside Dr, New York, NY 10027, USA",
                    "phone": "+12125551234",
                }
            ]
        }
    }
    
class DormCreate(DormBase):
    """Creation payload; ID is generated server-side but present in the base model."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Wien Hall",
                    "address": "70 Morningside Dr, New York, NY 10027, USA",
                    "phone": "+12125551234",
                }
            ]
        }
    }

class DormRead(DormBase):
    created_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Creation timestamp (UTC).",
        json_schema_extra={"example": "2025-01-15T10:20:30Z"},
    )
    updated_at: datetime = Field(
        default_factory=datetime.utcnow,
        description="Last update timestamp (UTC).",
        json_schema_extra={"example": "2025-01-16T12:00:00Z"},
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "name": "Wien Hall",
                    "address": "70 Morningside Dr, New York, NY 10027, USA",
                    "phone": "+12125551234",
                }
            ]
        }
    }
    
class DormUpdate(BaseModel):
    name: Optional[str] = Field(None, json_schema_extra={"example": "Wien Hall"})
    address: Optional[str] = Field(None, json_schema_extra={"example": "70 Morningside Dr, New York, NY 10027, USA"})
    phone: Optional[str] = Field(None, json_schema_extra={"example": "+12125551234"})
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "Wien Hall",
                    "address": "70 Morningside Dr, New York, NY 10027, USA",
                    "phone": "+12125551234",
                }
            ]
        }
    }