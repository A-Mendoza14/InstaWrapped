"""
The file that holds the schema/classes
that will be used to create objects
and connect to data tables.
"""
from typing import Optional

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

class User(Base):
    __tablename__ = "User"

    user_id: Mapped[int] = mapped_column(primary_key=True)
    user_name: Mapped[str]
    display_name: Mapped[Optional[str]]

class Follower(Base):
    __tablename__ = "followers_1"

    follower_id: Mapped[int] = mapped_column(ForeignKey("User.user_id"), primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("User.user_id"), primary_key=True)

class Message(Base):
    __tablename__ = "Message"

    message_id: Mapped[int] = mapped_column(primary_key=True)
    sender_id: Mapped[int] = mapped_column(ForeignKey("User.user_id"))
    recipient_id: Mapped[int] = mapped_column(ForeignKey("User.user_id"))
    text: Mapped[str] 

class Content(Base):
    __tablename__ = "Content"

    content_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("User.user_id"))
    post_time: Mapped[Optional[str]]
    content: Mapped[str]
    caption: Mapped[Optional[str]]
    category: Mapped[str]
    likes: Mapped[int]
    comments: Mapped[int]
    shares: Mapped[int]

class ActivitySession(Base):
    __tablename__ = "Activty_Session"
    session_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int]
    start_time: Mapped[str]
    duration: Mapped[Optional[int]]