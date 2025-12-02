"""
SQLAlchemy models for benchmarking.
"""

from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from sqlalchemy import ForeignKey, String, Text, Integer, Numeric, Date, DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    """Base class for SQLAlchemy models."""
    pass


class Author(Base):
    """Author model for SQLAlchemy."""

    __tablename__ = "sqlalchemy_authors"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    email: Mapped[str] = mapped_column(String(255), unique=True)
    bio: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Relationship
    books: Mapped[list["Book"]] = relationship(back_populates="author", cascade="all, delete-orphan")


class Publisher(Base):
    """Publisher model for SQLAlchemy."""

    __tablename__ = "sqlalchemy_publishers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    country: Mapped[str] = mapped_column(String(100))
    founded_year: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)

    # Relationship
    books: Mapped[list["Book"]] = relationship(back_populates="publisher", cascade="all, delete-orphan")


class Book(Base):
    """Book model for SQLAlchemy."""

    __tablename__ = "sqlalchemy_books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    isbn: Mapped[str] = mapped_column(String(20), unique=True)
    pages: Mapped[int] = mapped_column(Integer)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    published_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)

    # Foreign keys
    author_id: Mapped[int] = mapped_column(ForeignKey("sqlalchemy_authors.id", ondelete="CASCADE"))
    publisher_id: Mapped[int] = mapped_column(ForeignKey("sqlalchemy_publishers.id", ondelete="CASCADE"))

    # Relationships
    author: Mapped["Author"] = relationship(back_populates="books")
    publisher: Mapped["Publisher"] = relationship(back_populates="books")
    reviews: Mapped[list["Review"]] = relationship(back_populates="book", cascade="all, delete-orphan")


class Review(Base):
    """Review model for SQLAlchemy."""

    __tablename__ = "sqlalchemy_reviews"

    id: Mapped[int] = mapped_column(primary_key=True)
    rating: Mapped[int] = mapped_column(Integer)
    comment: Mapped[str] = mapped_column(Text)
    reviewer_name: Mapped[str] = mapped_column(String(255))
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())

    # Foreign key
    book_id: Mapped[int] = mapped_column(ForeignKey("sqlalchemy_books.id", ondelete="CASCADE"))

    # Relationship
    book: Mapped["Book"] = relationship(back_populates="reviews")
