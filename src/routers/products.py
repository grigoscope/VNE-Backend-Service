"""Product API routes."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from src import crud
from src.database import get_db
from src.schemas import ProductCreate, ProductRead, ProductUpdate


router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


@router.get("/", response_model=list[ProductRead])
def read_products(
    db: Annotated[Session, Depends(get_db)],
    search: str | None = Query(default=None, description="Search by product name"),
    category: str | None = Query(default=None, description="Filter by category"),
    is_active: bool | None = Query(default=None, description="Filter by active status"),
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
) -> list[ProductRead]:
    """
    Return product list with optional filters.

    Supports:
    - search by product name
    - category filtering
    - active status filtering
    - limit/offset pagination
    """
    return crud.get_products(
        db=db,
        search=search,
        category=category,
        is_active=is_active,
        limit=limit,
        offset=offset,
    )


@router.get("/{product_id}", response_model=ProductRead)
def read_product(
    product_id: int,
    db: Annotated[Session, Depends(get_db)],
) -> ProductRead:
    """
    Return one product by id.

    Raises:
        HTTPException: If product does not exist.
    """
    product = crud.get_product_by_id(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return product


@router.post(
    "/",
    response_model=ProductRead,
    status_code=status.HTTP_201_CREATED,
)
def create_product(
    product_data: ProductCreate,
    db: Annotated[Session, Depends(get_db)],
) -> ProductRead:
    """Create a new product."""
    return crud.create_product(db, product_data)


@router.patch("/{product_id}", response_model=ProductRead)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Annotated[Session, Depends(get_db)],
) -> ProductRead:
    """
    Partially update product by id.

    Raises:
        HTTPException: If product does not exist.
    """
    product = crud.get_product_by_id(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    return crud.update_product(db, product, product_data)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(
    product_id: int,
    db: Annotated[Session, Depends(get_db)],
) -> None:
    """
    Delete product by id.

    Raises:
        HTTPException: If product does not exist.
    """
    product = crud.get_product_by_id(db, product_id)

    if product is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found",
        )

    crud.delete_product(db, product)