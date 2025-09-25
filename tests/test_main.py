"""Tests for the FastAPI blog API."""

import pytest
from fastapi.testclient import TestClient

from app.main import app
from app import database

client = TestClient(app)


@pytest.fixture(autouse=True)
def run_around_tests():
    """Reset the database before each test."""
    database.db = []
    database.next_id = 1
    yield


def test_create_post():
    """Test creating a new post."""
    response = client.post(
        "/posts/", json={"title": "Test Title", "content": "Test Content"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Title"
    assert data["content"] == "Test Content"
    assert "id" in data
    assert "created_at" in data


def test_read_posts_empty():
    """Test reading all posts when there are none."""
    response = client.get("/posts/")
    assert response.status_code == 200
    assert response.json() == []


def test_read_posts_with_data():
    """Test reading all posts when there is data."""
    client.post("/posts/", json={"title": "Test Title 1", "content": "Test Content 1"})
    client.post("/posts/", json={"title": "Test Title 2", "content": "Test Content 2"})

    response = client.get("/posts/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Test Title 1"
    assert data[1]["title"] == "Test Title 2"


def test_read_post():
    """Test reading a single post by ID."""
    post_response = client.post(
        "/posts/", json={"title": "Test Title", "content": "Test Content"}
    )
    post_id = post_response.json()["id"]

    response = client.get(f"/posts/{post_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Title"
    assert data["content"] == "Test Content"
    assert data["id"] == post_id


def test_read_post_not_found():
    """Test reading a single post that does not exist."""
    response = client.get("/posts/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Post not found"}


def test_update_post():
    """Test updating an existing post."""
    post_response = client.post(
        "/posts/", json={"title": "Original Title", "content": "Original Content"}
    )
    post_id = post_response.json()["id"]

    response = client.put(
        f"/posts/{post_id}", json={"title": "Updated Title", "content": "Updated Content"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["content"] == "Updated Content"
    assert data["id"] == post_id


def test_update_post_not_found():
    """Test updating a post that does not exist."""
    response = client.put(
        "/posts/999", json={"title": "Updated Title"}
    )
    assert response.status_code == 404
    assert response.json() == {"detail": "Post not found"}


def test_delete_post():
    """Test deleting an existing post."""
    post_response = client.post(
        "/posts/", json={"title": "To Be Deleted", "content": "Delete me"}
    )
    post_id = post_response.json()["id"]

    response = client.delete(f"/posts/{post_id}")
    assert response.status_code == 204

    # Verify the post is gone
    get_response = client.get(f"/posts/{post_id}")
    assert get_response.status_code == 404


def test_delete_post_not_found():
    """Test deleting a post that does not exist."""
    response = client.delete("/posts/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Post not found"}