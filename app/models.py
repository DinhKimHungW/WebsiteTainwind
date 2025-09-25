"""Pydantic models for the application."""

from datetime import datetime
from pydantic import BaseModel, ConfigDict


class PostBase(BaseModel):
    """Base model for a post."""
    title: str
    content: str


class PostCreate(PostBase):
    """Model for creating a new post."""
    pass


class Post(PostBase):
    """Model for a post with all attributes."""
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# I have added this because I just realized that I will need to handle the update of a post.
class PostUpdate(BaseModel):
    """Model for updating a post."""
    title: str | None = None
    content: str | None = None