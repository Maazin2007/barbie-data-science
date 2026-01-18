"""
Response models for analytics endpoints

Pydantic models for response validation and documentation.
"""

from pydantic import BaseModel
from typing import Dict, List, Optional


class SpendingSummaryResponse(BaseModel):
    """Response model for spending summary endpoint"""
    total: float
    per_category: Dict[str, float]
    
    class Config:
        json_schema_extra = {
            "example": {
                "total": 540,
                "per_category": {
                    "entertainment": 200,
                    "sports": 340
                }
            }
        }


class CategoryBreakdownResponse(BaseModel):
    """Response model for category breakdown endpoint"""
    breakdown: Dict[str, float]  # category: percentage
    
    class Config:
        json_schema_extra = {
            "example": {
                "breakdown": {
                    "entertainment": 37.0,
                    "sports": 63.0
                }
            }
        }


class SubscriptionStatusResponse(BaseModel):
    """Response model for subscription status endpoint"""
    active: int
    cancelled: int
    expired: int
    
    class Config:
        json_schema_extra = {
            "example": {
                "active": 5,
                "cancelled": 2,
                "expired": 1
            }
        }


class MonthlyTrendItem(BaseModel):
    """Individual monthly trend item"""
    month: str
    total: float
    
    class Config:
        json_schema_extra = {
            "example": {
                "month": "Jan",
                "total": 200
            }
        }


class MonthlyTrendResponse(BaseModel):
    """Response model for monthly trend endpoint"""
    trends: List[MonthlyTrendItem]
    
    class Config:
        json_schema_extra = {
            "example": {
                "trends": [
                    {"month": "Jan", "total": 200},
                    {"month": "Feb", "total": 300},
                    {"month": "Mar", "total": 250}
                ]
            }
        }


class UpcomingRenewalItem(BaseModel):
    """Individual upcoming renewal item"""
    name: str
    renewalDate: str
    
    class Config:
        json_schema_extra = {
            "example": {
                "name": "Netflix",
                "renewalDate": "2026-02-01"
            }
        }


class UpcomingRenewalsResponse(BaseModel):
    """Response model for upcoming renewals endpoint"""
    renewals: List[UpcomingRenewalItem]
    
    class Config:
        json_schema_extra = {
            "example": {
                "renewals": [
                    {"name": "Netflix", "renewalDate": "2026-02-01"},
                    {"name": "Spotify", "renewalDate": "2026-02-05"}
                ]
            }
        }
