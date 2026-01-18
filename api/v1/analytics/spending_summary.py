"""
Spending Summary Endpoint

Returns total spending and spending per category for a user.
"""

from fastapi import APIRouter, Query, HTTPException
from typing import Optional
from models.responses import SpendingSummaryResponse
from services.analytics_service import AnalyticsService

router = APIRouter()
analytics_service = AnalyticsService()


@router.get("", response_model=SpendingSummaryResponse)
async def get_spending_summary(
    user_id: str = Query(..., description="User ID to fetch spending data for")
):
    """
    Get spending summary for a user
    
    - **user_id**: Required user ID to fetch spending data
    - Returns total spending and spending per category
    """
    try:
        result = await analytics_service.get_spending_summary(user_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
