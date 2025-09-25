"""CRUD functions for the application."""

from datetime import datetime, timezone
from typing import List, Optional
from . import models, database


def create_post(post: models.PostCreate) -> models.Post:
    """
    Create a new post and add it to the database.

    Args:
        post: The post to create.

    Returns:
        The created post.
    """
    global next_id
    new_post = models.Post(
        id=database.next_id,
        title=post.title,
        content=post.content,
        created_at=datetime.now(timezone.utc),
    )
    database.db.append(new_post)
    database.next_id += 1
    return new_post


def get_posts() -> List[models.Post]:
    """
    Get all posts from the database.

    Returns:
        A list of all posts.
    """
    return database.db


def get_post(post_id: int) -> Optional[models.Post]:
    """
    Get a single post by ID.

    Args:
        post_id: The ID of the post to get.

    Returns:
        The post with the given ID, or None if not found.
    """
    for post in database.db:
        if post.id == post_id:
            return post
    return None


def update_post(post_id: int, post_update: models.PostUpdate) -> Optional[models.Post]:
    """
    Update an existing post.

    Args:
        post_id: The ID of the post to update.
        post_update: The new data for the post.

    Returns:
        The updated post, or None if the post was not found.
    """
    for post in database.db:
        if post.id == post_id:
            if post_update.title is not None:
                post.title = post_update.title
            if post_update.content is not None:
                post.content = post_update.content
            return post
    return None


def delete_post(post_id: int) -> Optional[models.Post]:
    """
    Delete a post by ID.

    Args:
        post_id: The ID of the post to delete.

    Returns:
        The deleted post, or None if the post was not found.
    """
    post = get_post(post_id)
    if post:
        database.db.remove(post)
        return post
    return None