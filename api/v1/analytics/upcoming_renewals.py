"""
Upcoming Renewals Endpoint

Returns subscriptions renewing soon within the next N days.
"""

from fastapi import APIRouter, Query, HTTPException
from models.responses import UpcomingRenewalsResponse
from services.analytics_service import AnalyticsService

router = APIRouter()
analytics_service = AnalyticsService()


@router.get("", response_model=UpcomingRenewalsResponse)
async def get_upcoming_renewals(
    user_id: str = Query(..., description="User ID to fetch upcoming renewals for"),
    days: int = Query(30, ge=1, le=365, description="Number of days to look ahead (1-365)")
):
    """
    Get upcoming renewals for a user
    
    - **user_id**: Required user ID to fetch upcoming renewals
    - **days**: Optional number of days to look ahead (default: 30, max: 365)
    - Returns array of subscriptions renewing within the specified period
    """
    try:
        result = await analytics_service.get_upcoming_renewals(user_id, days)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
