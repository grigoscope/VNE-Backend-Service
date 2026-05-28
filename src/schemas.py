"""Pydantic schemas for request validation and API responses."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ProductBase(BaseModel):
    """Base product schema with shared fields."""

    name: str = Field(
        min_length=2,
        max_length=120,
        examples=["Techwear Jacket"],
    )
    category: str = Field(
        min_length=2,
        max_length=80,
        examples=["Jackets"],
    )
    description: Optional[str] = Field(
        default=None,
        examples=["Water-resistant black jacket with multiple pockets"],
    )
    price: float = Field(
        gt=0,
        examples=[129.99],
    )
    stock: int = Field(
        ge=0,
        examples=[12],
    )
    is_active: bool = Field(default=True)


class ProductCreate(ProductBase):
    """Schema for product creation."""

    pass


class ProductUpdate(BaseModel):
    """Schema for partial product update."""

    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=120,
    )
    category: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=80,
    )
    description: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    stock: Optional[int] = Field(default=None, ge=0)
    is_active: Optional[bool] = None


class ProductRead(ProductBase):
    """Schema returned from API responses."""

    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)