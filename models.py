from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    google_id = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    api_key_encrypted = Column(String, primary_key=False )
    settings_json = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Templates(Base):
    __tablename__ = 'templates'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    template_name = Column(String, primary_key=False )
    structure_json = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Reports(Base):
    __tablename__ = 'reports'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    template_id = Column(Integer, primary_key=False )
    input_prompt = Column(String, primary_key=False )
    final_report_text = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


