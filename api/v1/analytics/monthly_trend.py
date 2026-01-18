"""
Monthly Spending Trend Endpoint

Returns total spending per month for the past N months.
"""

from fastapi import APIRouter, Query, HTTPException
from typing import List
from models.responses import MonthlyTrendItem, MonthlyTrendResponse
from services.analytics_service import AnalyticsService

router = APIRouter()
analytics_service = AnalyticsService()


@router.get("", response_model=MonthlyTrendResponse)
async def get_monthly_trend(
    user_id: str = Query(..., description="User ID to fetch monthly trend for"),
    months: int = Query(6, ge=1, le=24, description="Number of months to retrieve (1-24)")
):
    """
    Get monthly spending trend for a user
    
    - **user_id**: Required user ID to fetch monthly trend
    - **months**: Optional number of months (default: 6, max: 24)
    - Returns array of monthly spending totals
    """
    try:
        result = await analytics_service.get_monthly_trend(user_id, months)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
