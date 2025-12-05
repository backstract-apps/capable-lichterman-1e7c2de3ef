from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    hourly_rate: Optional[float]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    hourly_rate: Optional[float]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class JobPosts(BaseModel):
    client_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    budget_type: Optional[str]=None
    fixed_budget: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadJobPosts(BaseModel):
    client_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    budget_type: Optional[str]=None
    fixed_budget: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Proposals(BaseModel):
    job_post_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    cover_letter: Optional[str]=None
    proposed_fee: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadProposals(BaseModel):
    job_post_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    cover_letter: Optional[str]=None
    proposed_fee: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Contracts(BaseModel):
    job_post_id: Optional[int]=None
    client_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    total_fee: Optional[float]=None
    status: Optional[str]=None
    start_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadContracts(BaseModel):
    job_post_id: Optional[int]=None
    client_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    total_fee: Optional[float]=None
    status: Optional[str]=None
    start_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Milestones(BaseModel):
    contract_id: Optional[int]=None
    title: Optional[str]=None
    payment_amount: Optional[float]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadMilestones(BaseModel):
    contract_id: Optional[int]=None
    title: Optional[str]=None
    payment_amount: Optional[float]=None
    due_date: Optional[datetime.date]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Transactions(BaseModel):
    contract_id: Optional[int]=None
    milestone_id: Optional[int]=None
    amount: Optional[float]=None
    fee_charged: Optional[float]=None
    type: Optional[str]=None
    status: Optional[str]=None
    processed_at: Optional[Any]=None


class ReadTransactions(BaseModel):
    contract_id: Optional[int]=None
    milestone_id: Optional[int]=None
    amount: Optional[float]=None
    fee_charged: Optional[float]=None
    type: Optional[str]=None
    status: Optional[str]=None
    processed_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    contract_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    reviewee_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None


class ReadReviews(BaseModel):
    contract_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    reviewee_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    hourly_rate: Optional[Any]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    full_name: Optional[str]=None
    hourly_rate: Optional[Any]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProposals(BaseModel):
    job_post_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    cover_letter: Optional[str]=None
    proposed_fee: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProposalsId(BaseModel):
    id: int = Field(...)
    job_post_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    cover_letter: Optional[str]=None
    proposed_fee: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostMilestones(BaseModel):
    contract_id: Optional[int]=None
    title: Optional[str]=None
    payment_amount: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutMilestonesId(BaseModel):
    id: int = Field(...)
    contract_id: Optional[int]=None
    title: Optional[str]=None
    payment_amount: Optional[Any]=None
    due_date: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostJobPosts(BaseModel):
    client_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    budget_type: Optional[str]=None
    fixed_budget: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutJobPostsId(BaseModel):
    id: int = Field(...)
    client_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    budget_type: Optional[str]=None
    fixed_budget: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTransactions(BaseModel):
    contract_id: Optional[int]=None
    milestone_id: Optional[int]=None
    amount: Optional[Any]=None
    fee_charged: Optional[Any]=None
    type: Optional[str]=None
    status: Optional[str]=None
    processed_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTransactionsId(BaseModel):
    id: int = Field(...)
    contract_id: Optional[int]=None
    milestone_id: Optional[int]=None
    amount: Optional[Any]=None
    fee_charged: Optional[Any]=None
    type: Optional[str]=None
    status: Optional[str]=None
    processed_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostContracts(BaseModel):
    job_post_id: Optional[int]=None
    client_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    total_fee: Optional[Any]=None
    status: Optional[str]=None
    start_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutContractsId(BaseModel):
    id: int = Field(...)
    job_post_id: Optional[int]=None
    client_id: Optional[int]=None
    freelancer_id: Optional[int]=None
    total_fee: Optional[Any]=None
    status: Optional[str]=None
    start_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    contract_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    reviewee_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: int = Field(...)
    contract_id: Optional[int]=None
    reviewer_id: Optional[int]=None
    reviewee_id: Optional[int]=None
    rating: Optional[int]=None
    comment: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProposalsIdQueryParams(BaseModel):
    """Query parameter validation for get_proposals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProposalsIdQueryParams(BaseModel):
    """Query parameter validation for delete_proposals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for get_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMilestonesIdQueryParams(BaseModel):
    """Query parameter validation for delete_milestones_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetJobPostsIdQueryParams(BaseModel):
    """Query parameter validation for get_job_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteJobPostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_job_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTransactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_transactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetContractsIdQueryParams(BaseModel):
    """Query parameter validation for get_contracts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteContractsIdQueryParams(BaseModel):
    """Query parameter validation for delete_contracts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
