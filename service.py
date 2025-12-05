from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_reviews(db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    hourly_rate: float = raw_data.hourly_rate
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "created_at": created_at,
        "hourly_rate": hourly_rate,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    full_name: str = raw_data.full_name
    hourly_rate: float = raw_data.hourly_rate
    is_verified: int = raw_data.is_verified
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "created_at": created_at,
            "hourly_rate": hourly_rate,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_proposals_id(db: Session, id: int):

    query = db.query(models.Proposals)
    query = query.filter(and_(models.Proposals.id == id))

    proposals_one = query.first()

    proposals_one = (
        (
            proposals_one.to_dict()
            if hasattr(proposals_one, "to_dict")
            else vars(proposals_one)
        )
        if proposals_one
        else proposals_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proposals_one": proposals_one},
    }
    return res


async def post_proposals(db: Session, raw_data: schemas.PostProposals):
    job_post_id: int = raw_data.job_post_id
    freelancer_id: int = raw_data.freelancer_id
    cover_letter: str = raw_data.cover_letter
    proposed_fee: float = raw_data.proposed_fee
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "created_at": created_at,
        "job_post_id": job_post_id,
        "cover_letter": cover_letter,
        "proposed_fee": proposed_fee,
        "freelancer_id": freelancer_id,
    }
    new_proposals = models.Proposals(**record_to_be_added)
    db.add(new_proposals)
    db.commit()
    db.refresh(new_proposals)
    proposals_inserted_record = new_proposals.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proposals_inserted_record": proposals_inserted_record},
    }
    return res


async def put_proposals_id(db: Session, raw_data: schemas.PutProposalsId):
    id: int = raw_data.id
    job_post_id: int = raw_data.job_post_id
    freelancer_id: int = raw_data.freelancer_id
    cover_letter: str = raw_data.cover_letter
    proposed_fee: float = raw_data.proposed_fee
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Proposals)
    query = query.filter(and_(models.Proposals.id == id))
    proposals_edited_record = query.first()

    if proposals_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at": created_at,
            "job_post_id": job_post_id,
            "cover_letter": cover_letter,
            "proposed_fee": proposed_fee,
            "freelancer_id": freelancer_id,
        }.items():
            setattr(proposals_edited_record, key, value)

        db.commit()
        db.refresh(proposals_edited_record)

        proposals_edited_record = (
            proposals_edited_record.to_dict()
            if hasattr(proposals_edited_record, "to_dict")
            else vars(proposals_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proposals_edited_record": proposals_edited_record},
    }
    return res


async def delete_proposals_id(db: Session, id: int):

    query = db.query(models.Proposals)
    query = query.filter(and_(models.Proposals.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        proposals_deleted = record_to_delete.to_dict()
    else:
        proposals_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proposals_deleted": proposals_deleted},
    }
    return res


async def get_milestones_id(db: Session, id: int):

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))

    milestones_one = query.first()

    milestones_one = (
        (
            milestones_one.to_dict()
            if hasattr(milestones_one, "to_dict")
            else vars(milestones_one)
        )
        if milestones_one
        else milestones_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_one": milestones_one},
    }
    return res


async def post_milestones(db: Session, raw_data: schemas.PostMilestones):
    contract_id: int = raw_data.contract_id
    title: str = raw_data.title
    payment_amount: float = raw_data.payment_amount
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "due_date": due_date,
        "created_at": created_at,
        "contract_id": contract_id,
        "payment_amount": payment_amount,
    }
    new_milestones = models.Milestones(**record_to_be_added)
    db.add(new_milestones)
    db.commit()
    db.refresh(new_milestones)
    milestones_inserted_record = new_milestones.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_inserted_record": milestones_inserted_record},
    }
    return res


async def put_milestones_id(db: Session, raw_data: schemas.PutMilestonesId):
    id: int = raw_data.id
    contract_id: int = raw_data.contract_id
    title: str = raw_data.title
    payment_amount: float = raw_data.payment_amount
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))
    milestones_edited_record = query.first()

    if milestones_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "due_date": due_date,
            "created_at": created_at,
            "contract_id": contract_id,
            "payment_amount": payment_amount,
        }.items():
            setattr(milestones_edited_record, key, value)

        db.commit()
        db.refresh(milestones_edited_record)

        milestones_edited_record = (
            milestones_edited_record.to_dict()
            if hasattr(milestones_edited_record, "to_dict")
            else vars(milestones_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_edited_record": milestones_edited_record},
    }
    return res


async def delete_milestones_id(db: Session, id: int):

    query = db.query(models.Milestones)
    query = query.filter(and_(models.Milestones.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        milestones_deleted = record_to_delete.to_dict()
    else:
        milestones_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_deleted": milestones_deleted},
    }
    return res


async def get_job_posts_id(db: Session, id: int):

    query = db.query(models.JobPosts)
    query = query.filter(and_(models.JobPosts.id == id))

    job_posts_one = query.first()

    job_posts_one = (
        (
            job_posts_one.to_dict()
            if hasattr(job_posts_one, "to_dict")
            else vars(job_posts_one)
        )
        if job_posts_one
        else job_posts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_posts_one": job_posts_one},
    }
    return res


async def post_job_posts(db: Session, raw_data: schemas.PostJobPosts):
    client_id: int = raw_data.client_id
    title: str = raw_data.title
    description: str = raw_data.description
    budget_type: str = raw_data.budget_type
    fixed_budget: float = raw_data.fixed_budget
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "title": title,
        "status": status,
        "client_id": client_id,
        "created_at": created_at,
        "budget_type": budget_type,
        "description": description,
        "fixed_budget": fixed_budget,
    }
    new_job_posts = models.JobPosts(**record_to_be_added)
    db.add(new_job_posts)
    db.commit()
    db.refresh(new_job_posts)
    job_posts_inserted_record = new_job_posts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_posts_inserted_record": job_posts_inserted_record},
    }
    return res


async def put_job_posts_id(db: Session, raw_data: schemas.PutJobPostsId):
    id: int = raw_data.id
    client_id: int = raw_data.client_id
    title: str = raw_data.title
    description: str = raw_data.description
    budget_type: str = raw_data.budget_type
    fixed_budget: float = raw_data.fixed_budget
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.JobPosts)
    query = query.filter(and_(models.JobPosts.id == id))
    job_posts_edited_record = query.first()

    if job_posts_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "client_id": client_id,
            "created_at": created_at,
            "budget_type": budget_type,
            "description": description,
            "fixed_budget": fixed_budget,
        }.items():
            setattr(job_posts_edited_record, key, value)

        db.commit()
        db.refresh(job_posts_edited_record)

        job_posts_edited_record = (
            job_posts_edited_record.to_dict()
            if hasattr(job_posts_edited_record, "to_dict")
            else vars(job_posts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_posts_edited_record": job_posts_edited_record},
    }
    return res


async def delete_job_posts_id(db: Session, id: int):

    query = db.query(models.JobPosts)
    query = query.filter(and_(models.JobPosts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        job_posts_deleted = record_to_delete.to_dict()
    else:
        job_posts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_posts_deleted": job_posts_deleted},
    }
    return res


async def get_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    transactions_one = query.first()

    transactions_one = (
        (
            transactions_one.to_dict()
            if hasattr(transactions_one, "to_dict")
            else vars(transactions_one)
        )
        if transactions_one
        else transactions_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_one": transactions_one},
    }
    return res


async def post_transactions(db: Session, raw_data: schemas.PostTransactions):
    contract_id: int = raw_data.contract_id
    milestone_id: int = raw_data.milestone_id
    amount: float = raw_data.amount
    fee_charged: float = raw_data.fee_charged
    type: str = raw_data.type
    status: str = raw_data.status
    processed_at: str = convert_to_datetime(raw_data.processed_at)

    record_to_be_added = {
        "type": type,
        "amount": amount,
        "status": status,
        "contract_id": contract_id,
        "fee_charged": fee_charged,
        "milestone_id": milestone_id,
        "processed_at": processed_at,
    }
    new_transactions = models.Transactions(**record_to_be_added)
    db.add(new_transactions)
    db.commit()
    db.refresh(new_transactions)
    transactions_inserted_record = new_transactions.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_inserted_record": transactions_inserted_record},
    }
    return res


async def put_transactions_id(db: Session, raw_data: schemas.PutTransactionsId):
    id: int = raw_data.id
    contract_id: int = raw_data.contract_id
    milestone_id: int = raw_data.milestone_id
    amount: float = raw_data.amount
    fee_charged: float = raw_data.fee_charged
    type: str = raw_data.type
    status: str = raw_data.status
    processed_at: str = convert_to_datetime(raw_data.processed_at)

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))
    transactions_edited_record = query.first()

    if transactions_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "amount": amount,
            "status": status,
            "contract_id": contract_id,
            "fee_charged": fee_charged,
            "milestone_id": milestone_id,
            "processed_at": processed_at,
        }.items():
            setattr(transactions_edited_record, key, value)

        db.commit()
        db.refresh(transactions_edited_record)

        transactions_edited_record = (
            transactions_edited_record.to_dict()
            if hasattr(transactions_edited_record, "to_dict")
            else vars(transactions_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_edited_record": transactions_edited_record},
    }
    return res


async def delete_transactions_id(db: Session, id: int):

    query = db.query(models.Transactions)
    query = query.filter(and_(models.Transactions.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        transactions_deleted = record_to_delete.to_dict()
    else:
        transactions_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_deleted": transactions_deleted},
    }
    return res


async def get_contracts_id(db: Session, id: int):

    query = db.query(models.Contracts)
    query = query.filter(and_(models.Contracts.id == id))

    contracts_one = query.first()

    contracts_one = (
        (
            contracts_one.to_dict()
            if hasattr(contracts_one, "to_dict")
            else vars(contracts_one)
        )
        if contracts_one
        else contracts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_one": contracts_one},
    }
    return res


async def post_contracts(db: Session, raw_data: schemas.PostContracts):
    job_post_id: int = raw_data.job_post_id
    client_id: int = raw_data.client_id
    freelancer_id: int = raw_data.freelancer_id
    total_fee: float = raw_data.total_fee
    status: str = raw_data.status
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "client_id": client_id,
        "total_fee": total_fee,
        "created_at": created_at,
        "start_date": start_date,
        "job_post_id": job_post_id,
        "freelancer_id": freelancer_id,
    }
    new_contracts = models.Contracts(**record_to_be_added)
    db.add(new_contracts)
    db.commit()
    db.refresh(new_contracts)
    contracts_inserted_record = new_contracts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_inserted_record": contracts_inserted_record},
    }
    return res


async def put_contracts_id(db: Session, raw_data: schemas.PutContractsId):
    id: int = raw_data.id
    job_post_id: int = raw_data.job_post_id
    client_id: int = raw_data.client_id
    freelancer_id: int = raw_data.freelancer_id
    total_fee: float = raw_data.total_fee
    status: str = raw_data.status
    start_date: datetime.date = convert_to_datetime(raw_data.start_date)
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Contracts)
    query = query.filter(and_(models.Contracts.id == id))
    contracts_edited_record = query.first()

    if contracts_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "client_id": client_id,
            "total_fee": total_fee,
            "created_at": created_at,
            "start_date": start_date,
            "job_post_id": job_post_id,
            "freelancer_id": freelancer_id,
        }.items():
            setattr(contracts_edited_record, key, value)

        db.commit()
        db.refresh(contracts_edited_record)

        contracts_edited_record = (
            contracts_edited_record.to_dict()
            if hasattr(contracts_edited_record, "to_dict")
            else vars(contracts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_edited_record": contracts_edited_record},
    }
    return res


async def delete_contracts_id(db: Session, id: int):

    query = db.query(models.Contracts)
    query = query.filter(and_(models.Contracts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        contracts_deleted = record_to_delete.to_dict()
    else:
        contracts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_deleted": contracts_deleted},
    }
    return res


async def get_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(db: Session, raw_data: schemas.PostReviews):
    contract_id: int = raw_data.contract_id
    reviewer_id: int = raw_data.reviewer_id
    reviewee_id: int = raw_data.reviewee_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "rating": rating,
        "comment": comment,
        "created_at": created_at,
        "contract_id": contract_id,
        "reviewee_id": reviewee_id,
        "reviewer_id": reviewer_id,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def put_reviews_id(db: Session, raw_data: schemas.PutReviewsId):
    id: int = raw_data.id
    contract_id: int = raw_data.contract_id
    reviewer_id: int = raw_data.reviewer_id
    reviewee_id: int = raw_data.reviewee_id
    rating: int = raw_data.rating
    comment: str = raw_data.comment
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "comment": comment,
            "created_at": created_at,
            "contract_id": contract_id,
            "reviewee_id": reviewee_id,
            "reviewer_id": reviewer_id,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()
        db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(db: Session, id: int):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_job_posts(db: Session):

    query = db.query(models.JobPosts)

    job_posts_all = query.all()
    job_posts_all = (
        [new_data.to_dict() for new_data in job_posts_all]
        if job_posts_all
        else job_posts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"job_posts_all": job_posts_all},
    }
    return res


async def get_contracts(db: Session):

    query = db.query(models.Contracts)

    contracts_all = query.all()
    contracts_all = (
        [new_data.to_dict() for new_data in contracts_all]
        if contracts_all
        else contracts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"contracts_all": contracts_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_milestones(db: Session):

    query = db.query(models.Milestones)

    milestones_all = query.all()
    milestones_all = (
        [new_data.to_dict() for new_data in milestones_all]
        if milestones_all
        else milestones_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"milestones_all": milestones_all},
    }
    return res


async def get_proposals(db: Session):

    query = db.query(models.Proposals)

    proposals_all = query.all()
    proposals_all = (
        [new_data.to_dict() for new_data in proposals_all]
        if proposals_all
        else proposals_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"proposals_all": proposals_all},
    }
    return res


async def get_transactions(db: Session):

    query = db.query(models.Transactions)

    transactions_all = query.all()
    transactions_all = (
        [new_data.to_dict() for new_data in transactions_all]
        if transactions_all
        else transactions_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"transactions_all": transactions_all},
    }
    return res
