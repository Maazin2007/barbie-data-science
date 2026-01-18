"""
Category Breakdown Endpoint

Returns percentage breakdown of spending by category.
"""

from fastapi import APIRouter, Query, HTTPException
from typing import Dict
from models.responses import CategoryBreakdownResponse
from services.analytics_service import AnalyticsService

router = APIRouter()
analytics_service = AnalyticsService()


@router.get("", response_model=CategoryBreakdownResponse)
async def get_category_breakdown(
    user_id: str = Query(..., description="User ID to fetch category breakdown for")
):
    """
    Get category breakdown for a user
    
    - **user_id**: Required user ID to fetch category data
    - Returns percentage breakdown of spending by category
    """
    try:
        result = await analytics_service.get_category_breakdown(user_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
