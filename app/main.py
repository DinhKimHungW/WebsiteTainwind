"""Main application file for the FastAPI blog API."""

from typing import List

from fastapi import FastAPI, HTTPException, status
from . import crud, models

app = FastAPI()


@app.post("/posts/", response_model=models.Post, status_code=status.HTTP_201_CREATED)
def create_post(post: models.PostCreate):
    """
    Create a new post.

    Args:
        post: The post to create.

    Returns:
        The created post.
    """
    return crud.create_post(post)


@app.get("/posts/", response_model=List[models.Post])
def read_posts():
    """
    Get all posts.

    Returns:
        A list of all posts.
    """
    return crud.get_posts()


@app.get("/posts/{post_id}", response_model=models.Post)
def read_post(post_id: int):
    """
    Get a single post by ID.

    Args:
        post_id: The ID of the post to get.

    Raises:
        HTTPException: If the post is not found.

    Returns:
        The post with the given ID.
    """
    db_post = crud.get_post(post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post


@app.put("/posts/{post_id}", response_model=models.Post)
def update_post(post_id: int, post: models.PostUpdate):
    """
    Update an existing post.

    Args:
        post_id: The ID of the post to update.
        post: The new data for the post.

    Raises:
        HTTPException: If the post is not found.

    Returns:
        The updated post.
    """
    db_post = crud.update_post(post_id, post)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return db_post


@app.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post_id: int):
    """
    Delete a post by ID.

    Args:
        post_id: The ID of the post to delete.

    Raises:
        HTTPException: If the post is not found.
    """
    db_post = crud.delete_post(post_id)
    if db_post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    return