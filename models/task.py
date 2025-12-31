# This file is used to Define Table structure of the database, holds database models, defines task model (Blueprint of the database table)

from flask_sqlalchemy import SQLAlchemy
import enum
from sqlalchemy import Integer, String, Enum
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from app import app
import datetime


class Base(DeclarativeBase):
    pass



db = SQLAlchemy(model_class=Base)
db.init_app(app)

class Status (enum.Enum):
    PENDING = 'Pending'
    COMPLETED = 'Completed'



class Task(db.Model):
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(unique=True)
    description: Mapped[str]
    status: Mapped[Enum] = mapped_column(Enum(Status), nullable=False, default=Status.PENDING)