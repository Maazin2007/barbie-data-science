"""
Subscription Status Endpoint

Returns the count of subscriptions by status (active, cancelled, expired).
"""

from fastapi import APIRouter, Query, HTTPException
from models.responses import SubscriptionStatusResponse
from services.analytics_service import AnalyticsService

router = APIRouter()
analytics_service = AnalyticsService()


@router.get("", response_model=SubscriptionStatusResponse)
async def get_subscription_status(
    user_id: str = Query(..., description="User ID to fetch subscription status for")
):
    """
    Get subscription status breakdown for a user
    
    - **user_id**: Required user ID to fetch subscription status
    - Returns count of subscriptions by status (active, cancelled, expired)
    """
    try:
        result = await analytics_service.get_subscription_status(user_id)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
