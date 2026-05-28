"""Application entry point."""

from fastapi import FastAPI

from src.routers.products import router as products_router


def create_app() -> FastAPI:
    """
    Create and configure FastAPI application.

    Returns:
        Configured FastAPI application instance.
    """
    app = FastAPI(
        title="FastAPI Product Catalog API",
        description="REST API for an e-commerce product catalog.",
        version="1.0.0",
    )

    app.include_router(products_router)

    @app.get("/")
    def root() -> dict[str, str]:
        """Return basic service information."""
        return {
            "message": "FastAPI Product Catalog API is running",
            "docs": "/docs",
        }

    return app


app = create_app()