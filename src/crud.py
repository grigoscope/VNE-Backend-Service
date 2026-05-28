"""CRUD operations for product catalog."""

from sqlalchemy import select
from sqlalchemy.orm import Session

from src.models import Product
from src.schemas import ProductCreate, ProductUpdate


def get_products(
    db: Session,
    search: str | None = None,
    category: str | None = None,
    is_active: bool | None = None,
    limit: int = 20,
    offset: int = 0,
) -> list[Product]:
    """
    Return products with optional filtering and pagination.

    Args:
        db: Active SQLAlchemy session.
        search: Optional product name search string.
        category: Optional category filter.
        is_active: Optional active status filter.
        limit: Maximum number of products to return.
        offset: Number of products to skip.

    Returns:
        List of products.
    """
    query = select(Product)

    if search:
        query = query.where(Product.name.ilike(f"%{search}%"))

    if category:
        query = query.where(Product.category == category)

    if is_active is not None:
        query = query.where(Product.is_active == is_active)

    query = query.offset(offset).limit(limit)

    return list(db.scalars(query).all())


def get_product_by_id(db: Session, product_id: int) -> Product | None:
    """
    Return product by id.

    Args:
        db: Active SQLAlchemy session.
        product_id: Product id.

    Returns:
        Product object if found, otherwise None.
    """
    return db.get(Product, product_id)


def create_product(db: Session, product_data: ProductCreate) -> Product:
    """
    Create a new product.

    Args:
        db: Active SQLAlchemy session.
        product_data: Validated product creation data.

    Returns:
        Created product.
    """
    product = Product(**product_data.model_dump())

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def update_product(
    db: Session,
    product: Product,
    product_data: ProductUpdate,
) -> Product:
    """
    Update an existing product.

    Args:
        db: Active SQLAlchemy session.
        product: Product object to update.
        product_data: Partial product update data.

    Returns:
        Updated product.
    """
    update_data = product_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(product, field, value)

    db.commit()
    db.refresh(product)

    return product


def delete_product(db: Session, product: Product) -> None:
    """
    Delete product from database.

    Args:
        db: Active SQLAlchemy session.
        product: Product object to delete.
    """
    db.delete(product)
    db.commit()