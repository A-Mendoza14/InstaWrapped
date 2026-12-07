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

    id: Mapped[int] = mapped_column(primary_key=True)
    user_name: Mapped[str]
    display_name: Mapped[str]

class Follower(Base):
    __tablename__ = "followers_1"

    follower_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey("User.id"))

class Message(Base):
    __tablename__ = "Message"

    message_id: Mapped[int] = mapped_column(primary_key=True)
    sender_id: Mapped[int] = mapped_column(ForeignKey("User.id"))
    recipient_id: Mapped[int] = mapped_column(ForeignKey("User.id"))
    text: Mapped[str] 

class Content(Base):
    __tablename__ = "Content"

    content_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("User.id"))
    post_time: Mapped[str]
    content: Mapped[str]
    caption: Mapped[str]

class Activity_Session(Base):
    session_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int]
    start_time: Mapped[str]
    duration: Mapped[int]