# This file is used to Define Table structure of the database, holds database models, defines task model (Blueprint of the database table)

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from app import app
import datetime


class Base(DeclarativeBase):
    pass



db = SQLAlchemy(model_class=Base)
db.init_app(app)

class Event(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(200), nullable = False)
    desc = db.Column(db.string(200), nullable = False)
    date = db.Column(db.Date)