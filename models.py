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
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    hourly_rate = Column(Float, primary_key=False )
    is_verified = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class JobPosts(Base):
    __tablename__ = 'job_posts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    client_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    description = Column(String, primary_key=False )
    budget_type = Column(String, primary_key=False )
    fixed_budget = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Proposals(Base):
    __tablename__ = 'proposals'
    id = Column(Integer, primary_key=True, autoincrement=True )
    job_post_id = Column(Integer, primary_key=False )
    freelancer_id = Column(Integer, primary_key=False )
    cover_letter = Column(String, primary_key=False )
    proposed_fee = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Contracts(Base):
    __tablename__ = 'contracts'
    id = Column(Integer, primary_key=True, autoincrement=True )
    job_post_id = Column(Integer, primary_key=False )
    client_id = Column(Integer, primary_key=False )
    freelancer_id = Column(Integer, primary_key=False )
    total_fee = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    start_date = Column(Date, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Milestones(Base):
    __tablename__ = 'milestones'
    id = Column(Integer, primary_key=True, autoincrement=True )
    contract_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    payment_amount = Column(Float, primary_key=False )
    due_date = Column(Date, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Transactions(Base):
    __tablename__ = 'transactions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    contract_id = Column(Integer, primary_key=False )
    milestone_id = Column(Integer, primary_key=False )
    amount = Column(Float, primary_key=False )
    fee_charged = Column(Float, primary_key=False )
    type = Column(String, primary_key=False )
    status = Column(String, primary_key=False )
    processed_at = Column(DateTime, primary_key=False )


class Reviews(Base):
    __tablename__ = 'reviews'
    id = Column(Integer, primary_key=True, autoincrement=True )
    contract_id = Column(Integer, primary_key=False )
    reviewer_id = Column(Integer, primary_key=False )
    reviewee_id = Column(Integer, primary_key=False )
    rating = Column(Integer, primary_key=False )
    comment = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


