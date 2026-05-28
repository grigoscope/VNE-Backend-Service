"""Docker Compose smoke tests.

These tests check that the project can be started as a real Docker Compose
application with FastAPI, PostgreSQL and Alembic migrations.
"""

import os
import shutil
import subprocess
import time
from collections.abc import Generator

import httpx
import pytest


DOCKER_TEST_ENABLED = os.getenv("RUN_DOCKER_TESTS") == "1"

COMPOSE_COMMAND = [
    "docker",
    "compose",
    "-f",
    "docker-compose.yml",
    "-f",
    "docker-compose.test.yml",
    "-p",
    "product_catalog_test",
]

API_URL = "http://127.0.0.1:8010"


def run_command(command: list[str], timeout: int = 120) -> subprocess.CompletedProcess[str]:
    """
    Run shell command and return completed process.

    Args:
        command: Command and arguments.
        timeout: Command timeout in seconds.

    Returns:
        Completed process object.

    Raises:
        AssertionError: If command finished with non-zero exit code.
    """
    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        timeout=timeout,
        check=False,
    )

    assert result.returncode == 0, (
        f"Command failed: {' '.join(command)}\n"
        f"STDOUT:\n{result.stdout}\n"
        f"STDERR:\n{result.stderr}"
    )

    return result


def wait_for_api(url: str, timeout: int = 60) -> None:
    """
    Wait until API becomes available.

    Args:
        url: API base URL.
        timeout: Timeout in seconds.

    Raises:
        AssertionError: If API did not become available.
    """
    deadline = time.time() + timeout

    while time.time() < deadline:
        try:
            response = httpx.get(f"{url}/", timeout=2)

            if response.status_code == 200:
                return

        except httpx.HTTPError:
            time.sleep(1)

    raise AssertionError(f"API did not start within {timeout} seconds")


@pytest.fixture(scope="session")
def docker_compose_app() -> Generator[None, None, None]:
    """
    Start Docker Compose application for smoke tests.

    The stack is removed with volumes after tests are finished.
    """
    if not DOCKER_TEST_ENABLED:
        pytest.skip("Docker tests are disabled. Set RUN_DOCKER_TESTS=1 to run them.")

    if shutil.which("docker") is None:
        pytest.skip("Docker is not installed or not available in PATH.")

    run_command(COMPOSE_COMMAND + ["down", "-v"], timeout=60)
    run_command(COMPOSE_COMMAND + ["up", "--build", "-d"], timeout=180)

    try:
        wait_for_api(API_URL)
        yield
    finally:
        run_command(COMPOSE_COMMAND + ["down", "-v"], timeout=60)


@pytest.mark.docker
def test_docker_api_root_endpoint(docker_compose_app: None) -> None:
    """Test that API container responds on root endpoint."""
    response = httpx.get(f"{API_URL}/", timeout=5)

    assert response.status_code == 200
    assert response.json() == {
        "message": "FastAPI Product Catalog API is running",
        "docs": "/docs",
    }


@pytest.mark.docker
def test_docker_api_docs_available(docker_compose_app: None) -> None:
    """Test that Swagger documentation is available."""
    response = httpx.get(f"{API_URL}/docs", timeout=5)

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]


@pytest.mark.docker
def test_docker_create_and_read_product(docker_compose_app: None) -> None:
    """Test product creation and reading through Dockerized API."""
    payload = {
        "name": "Docker Test Jacket",
        "category": "Jackets",
        "description": "Product created during Docker smoke test",
        "price": 149.99,
        "stock": 5,
        "is_active": True,
    }

    create_response = httpx.post(
        f"{API_URL}/products/",
        json=payload,
        timeout=5,
    )

    assert create_response.status_code == 201

    product = create_response.json()

    assert product["name"] == payload["name"]
    assert product["category"] == payload["category"]

    read_response = httpx.get(
        f"{API_URL}/products/{product['id']}",
        timeout=5,
    )

    assert read_response.status_code == 200
    assert read_response.json()["name"] == payload["name"]


@pytest.mark.docker
def test_docker_postgres_has_migrated_tables(docker_compose_app: None) -> None:
    """Test that Alembic migrations created required PostgreSQL tables."""
    result = run_command(
        COMPOSE_COMMAND
        + [
            "exec",
            "-T",
            "db",
            "psql",
            "-U",
            "postgres",
            "-d",
            "product_catalog",
            "-c",
            "\\dt",
        ],
        timeout=30,
    )

    assert "products" in result.stdout
    assert "alembic_version" in result.stdout