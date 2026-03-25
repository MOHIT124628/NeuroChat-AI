from sqlalchemy import Column, DateTime, ForeignKey, Integer, String
from sqlalchemy.sql import func
from .db import Base


class Conversation(Base):
    __tablename__="conversations"

    id=Column(Integer,primary_key=True)
    title=Column(String,default="New Chat")
    create_at=Column(DateTime(timezone=True),server_default=func.now())

class Message(Base):
    __tablename__="message"

    id=Column(Integer,primary_key=True)
    conversation_id=Column(Integer,ForeignKey("conversations.id"))
    role=Column(String)
    content=Column(String)
    create_at=Column(DateTime(timezone=True),server_default=func.now())