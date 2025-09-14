from __future__ import annotations

from typing import Optional
from uuid import UUID, uuid4
from datetime import datetime
from pydantic import BaseModel, Field

class CourseBase(BaseModel):
    id: UUID = Field(
        default_factory=uuid4,
        description="Persistent Course ID (server-generated).",
        json_schema_extra={"example": "550e8400-e29b-41d4-a716-446655440000"},
    )
    course_number: str = Field(
        ...,
        description="Course number.",
        json_schema_extra={"example": "COMS1001"},
    )
    name: str = Field(
        ...,
        description="Course name.",
        json_schema_extra={"example": "Introduction to Computer Science"},
    )
    description: Optional[str] = Field(
        None,
        description="Course description.",
        json_schema_extra={"example": "This course is an introduction to computer science."},
    )
    instructor: Optional[str] = Field(
        None,
        description="Instructor name.",
        json_schema_extra={"example": "John Doe"},
    )
    credits: int = Field(
        ...,
        description="Course credits.",
        json_schema_extra={"example": 3},
    )
    department: str = Field(
        ...,
        description="Department name.",
        json_schema_extra={"example": "Computer Science"},
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "id": "550e8400-e29b-41d4-a716-446655440000",
                    "course_number": "COMS1001",
                    "name": "Introduction to Computer Science",
                    "description": "This course is an introduction to computer science.",
                    "instructor": "John Doe",
                    "credits": 3,
                    "department": "Computer Science",
                }
            ]
        }
    }
    
class CourseCreate(CourseBase):
    """Creation payload; ID is generated server-side but present in the base model."""
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "course_number": "COMS1001",
                    "name": "Introduction to Computer Science",
                    "description": "This course is an introduction to computer science.",
                    "instructor": "John Doe",
                    "credits": 3,
                    "department": "Computer Science",
                }
            ]
        }
    }
    
class CourseRead(CourseBase):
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
                    "course_number": "COMS1001",
                    "name": "Introduction to Computer Science",
                    "description": "This course is an introduction to computer science.",
                    "instructor": "John Doe",
                    "credits": 3,
                    "department": "Computer Science",
                    "created_at": "2025-01-15T10:20:30Z",
                    "updated_at": "2025-01-16T12:00:00Z",
                }
            ]
        }
    }
    
class CourseUpdate(BaseModel):
    course_number: Optional[str] = Field(None, json_schema_extra={"example": "COMS1001"})
    name: Optional[str] = Field(None, json_schema_extra={"example": "Introduction to Computer Science"})
    description: Optional[str] = Field(None, json_schema_extra={"example": "This course is an introduction to computer science."})
    instructor: Optional[str] = Field(None, json_schema_extra={"example": "John Doe"})
    credits: Optional[int] = Field(None, json_schema_extra={"example": 3})
    department: Optional[str] = Field(None, json_schema_extra={"example": "Computer Science"})
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "course_number": "COMS1001",
                    "name": "Introduction to Computer Science",
                    "description": "This course is an introduction to computer science.",
                    "instructor": "John Doe",
                    "credits": 3,
                    "department": "Computer Science",
                }
            ]
        }
    }