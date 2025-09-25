"""In-memory database for storing posts."""

from typing import List
from .models import Post

# In-memory database
db: List[Post] = []
next_id = 1