"""
Tortoise ORM models for benchmarking.
"""

from tortoise import fields
from tortoise.models import Model


class Author(Model):
    """Author model for Tortoise ORM."""

    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255)
    email = fields.CharField(max_length=255, unique=True)
    bio = fields.TextField(null=True)
    created_at = fields.DatetimeField(auto_now_add=True)

    # Reverse relation
    books: fields.ReverseRelation["Book"]

    class Meta:
        table = "tortoise_authors"


class Publisher(Model):
    """Publisher model for Tortoise ORM."""

    id = fields.IntField(pk=True)
    name = fields.CharField(max_length=255)
    country = fields.CharField(max_length=100)
    founded_year = fields.IntField(null=True)

    # Reverse relation
    books: fields.ReverseRelation["Book"]

    class Meta:
        table = "tortoise_publishers"


class Book(Model):
    """Book model for Tortoise ORM."""

    id = fields.IntField(pk=True)
    title = fields.CharField(max_length=255)
    isbn = fields.CharField(max_length=20, unique=True)
    pages = fields.IntField()
    price = fields.DecimalField(max_digits=10, decimal_places=2)
    published_date = fields.DateField(null=True)

    # Foreign keys
    author = fields.ForeignKeyField(
        "models.Author", related_name="books", on_delete=fields.CASCADE
    )
    publisher = fields.ForeignKeyField(
        "models.Publisher", related_name="books", on_delete=fields.CASCADE
    )

    class Meta:
        table = "tortoise_books"


class Review(Model):
    """Review model for Tortoise ORM."""

    id = fields.IntField(pk=True)
    rating = fields.IntField()
    comment = fields.TextField()
    reviewer_name = fields.CharField(max_length=255)
    created_at = fields.DatetimeField(auto_now_add=True)

    # Foreign key
    book = fields.ForeignKeyField(
        "models.Book", related_name="reviews", on_delete=fields.CASCADE
    )

    class Meta:
        table = "tortoise_reviews"
